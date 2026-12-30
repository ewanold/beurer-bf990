package org.beurer.bf990;

import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;
import android.content.SharedPreferences;
import android.net.Network;
import android.net.NetworkCapabilities;
import android.net.NetworkRequest;
import android.os.Build;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.function.BooleanSupplier;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

/**
 * Sends stored readings to the optional web page. The system starts the job when Wi-Fi is available, also after
 * a restart of the phone. Readings stay pending in HistoryStore until the web page has acknowledged them.
 */
public final class UploadService extends JobService {
    static final String ADDRESS="upload_url", LAST="upload_last", ERROR="upload_error";
    private static final int JOB=1, BATCH=500, TIMEOUT=10000, MAX_REPLY=64*1024;
    /** Wait before the next attempt when Wi-Fi is on but the web page was not reached, e.g. on another network. */
    private static final long RETRY=30*60*1000L;
    private volatile Thread worker;

    /** Replaces a waiting or running attempt; without an address nothing is ever sent. */
    static void schedule(Context context,long delay){
        JobScheduler jobs=context.getSystemService(JobScheduler.class);
        if(context.getSharedPreferences("scale",MODE_PRIVATE).getString(ADDRESS,"").isEmpty()){jobs.cancel(JOB);return;}
        JobInfo.Builder job=new JobInfo.Builder(JOB,new ComponentName(context,UploadService.class)).setPersisted(true).setMinimumLatency(delay);
        // By default a request excludes VPNs, and the job would never start while one is active, e.g. an ad blocker.
        if(Build.VERSION.SDK_INT>=28)job.setRequiredNetwork(new NetworkRequest.Builder().addTransportType(NetworkCapabilities.TRANSPORT_WIFI).removeCapability(NetworkCapabilities.NET_CAPABILITY_NOT_VPN).build());
        else job.setRequiredNetworkType(JobInfo.NETWORK_TYPE_UNMETERED);
        jobs.schedule(job.build());
    }

    /** Returns the address with scheme and final slash, or an empty string for no upload. */
    static String normalize(String input){
        String s=input.trim();if(s.isEmpty())return s;
        if(!s.contains("://"))s="http://"+s;
        if(!s.endsWith("/"))s+="/";
        try{URL url=new URL(s);if(!url.getProtocol().matches("https?")||url.getHost().isEmpty()||url.getQuery()!=null||url.getRef()!=null)throw new IllegalArgumentException(input);}
        catch(java.net.MalformedURLException e){throw new IllegalArgumentException(input,e);}
        return s;
    }

    @Override public boolean onStartJob(JobParameters params){
        Thread t=new Thread(()->run(params),"upload");worker=t;t.start();return true;
    }
    /** Wi-Fi was lost or a newer job replaces this one. Sending a batch twice is harmless. */
    @Override public boolean onStopJob(JobParameters params){Thread t=worker;worker=null;if(t!=null)t.interrupt();return true;}

    private void run(JobParameters params){
        boolean retry=false;
        try{sendPending(this,Build.VERSION.SDK_INT>=28?params.getNetwork():null,this::current);}
        catch(IOException|JSONException|RuntimeException e){retry=true;}
        if(!current())return;
        Context app=getApplicationContext();
        jobFinished(params,false);
        if(retry)schedule(app,RETRY);
    }
    private boolean current(){return Thread.currentThread()==worker;}

    /** Sends everything that is waiting, records the outcome for Settings and returns the number of readings sent. */
    static int sendPending(Context context,Network network,BooleanSupplier current) throws IOException,JSONException {
        SharedPreferences prefs=context.getSharedPreferences("scale",MODE_PRIVATE);
        String address=prefs.getString(ADDRESS,"");if(address.isEmpty())return 0;
        HistoryStore store=new HistoryStore(context);
        try{
            int sent=send(store,network,address,current);
            if(current.getAsBoolean()){
                SharedPreferences.Editor edit=prefs.edit().remove(ERROR);
                if(sent>0)edit.putLong(LAST,System.currentTimeMillis());
                edit.apply();
            }
            return sent;
        }catch(IOException|JSONException|RuntimeException e){
            if(current.getAsBoolean())prefs.edit().putString(ERROR,e.getMessage()==null?e.getClass().getSimpleName():e.getMessage()).apply();
            throw e;
        }finally{store.close();}
    }

    private static int send(HistoryStore store,Network network,String address,BooleanSupplier current) throws IOException,JSONException {
        URL api=new URL(address+"cgi/api.cgi");
        // Another network may use the same address: identify the web page before sending any reading.
        if(request(network,new URL(api+"?status=1"),null).optInt("readings",-1)==0)store.clearUploads();
        int sent=0;
        for(List<HistoryStore.Raw> rows;current.getAsBoolean()&&!(rows=store.pendingUploads(BATCH)).isEmpty();sent+=rows.size()){
            JSONArray readings=new JSONArray();
            for(HistoryStore.Raw r:rows)readings.put(new JSONObject().put("user",r.user).put("day",r.day).put("weight",Backup.hex(r.weight)).put("body",r.body==null?JSONObject.NULL:Backup.hex(r.body)));
            JSONObject reply=request(network,api,new JSONObject().put("format","bf990-upload").put("version",1).put("readings",readings));
            if(!reply.optBoolean("ok")||reply.optInt("accepted",-1)!=rows.size())throw new IOException("Upload was not acknowledged");
            if(!current.getAsBoolean())break;
            store.markUploaded(rows);
        }
        return sent;
    }

    /** Opens the web page's archive as a file in the format of Backup, over the phone's current connection. */
    static InputStream openBackup(String address) throws IOException {
        HttpURLConnection c=(HttpURLConnection)new URL(address+"cgi/api.cgi?backup=1").openConnection();
        c.setConnectTimeout(TIMEOUT);c.setReadTimeout(TIMEOUT);c.setInstanceFollowRedirects(false);c.setUseCaches(false);
        int code=c.getResponseCode();
        if(code!=200||!"application/zip".equals(c.getContentType())){c.disconnect();throw new IOException("No BF990 backup at this address (HTTP "+code+")");}
        return c.getInputStream();
    }

    private static JSONObject request(Network network,URL url,JSONObject body) throws IOException {
        HttpURLConnection c=(HttpURLConnection)(network==null?url.openConnection():network.openConnection(url));
        try{
            c.setConnectTimeout(TIMEOUT);c.setReadTimeout(TIMEOUT);c.setInstanceFollowRedirects(false);c.setUseCaches(false);
            if(body!=null){
                byte[] data=body.toString().getBytes(StandardCharsets.UTF_8);
                c.setRequestMethod("POST");c.setDoOutput(true);c.setRequestProperty("Content-Type","application/json");c.setFixedLengthStreamingMode(data.length);
                try(OutputStream out=c.getOutputStream()){out.write(data);}
            }
            int code=c.getResponseCode();JSONObject reply;
            try(InputStream in=code<400?c.getInputStream():c.getErrorStream()){reply=new JSONObject(in==null?"":read(in));}
            catch(JSONException e){reply=new JSONObject();}
            if(!"bf990-web".equals(reply.optString("app")))throw new IOException("No BF990 web page at this address (HTTP "+code+")");
            if(code!=200)throw new IOException("HTTP "+code+": "+reply.optString("error"));
            return reply;
        }finally{c.disconnect();}
    }
    private static String read(InputStream in) throws IOException {
        ByteArrayOutputStream out=new ByteArrayOutputStream();byte[] buf=new byte[4096];
        for(int n;(n=in.read(buf))>0&&out.size()<=MAX_REPLY;)out.write(buf,0,n);
        return out.toString("UTF-8");
    }
}
