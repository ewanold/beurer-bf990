# BF990 web timeline

A separate sub-project: a small web page for the home network that shows the Timeline page of the Android app. It is the owner's private setup and not needed for the app. Project-wide rules are in [AGENTS.md](../../AGENTS.md).

## Status: 2026-12-30

- Web page and API run on the owner's server (Apache, Python 3.6). API tests pass; the page was checked with synthetic data in light and dark mode.
- App upload: the debug APK is built. Tested in the API 36 emulator with synthetic data and a local copy of the web app: database update from version 1, first upload of 701 readings, a changed reading delivered after Wi-Fi came back with the app closed, and the 30-minute retry when the server is unreachable. Works on the owner's phone since 2026-12-30 (GrapheneOS, 55 readings waiting before the first upload). Delayed delivery of a real measurement is not confirmed yet.
- **Restore from web page** passed in the emulator with synthetic data; not yet tried on a second device.

## Next steps

1. Take a measurement with Wi-Fi off, turn it on later, and check that the reading arrives without opening the app.
2. Restrict the page to the home network in the Apache configuration (`Require ip ...`).
3. Restore on another device, see [Restoring a phone](#restoring-a-phone).

## Parts

| Path | Purpose |
|---|---|
| `index.html`, `timeline.js` | Page: last upload, 28 days / 6 months / all, five charts with trend line. A user selection appears with more than one user. German or English by browser language, or as chosen in the selector (saved in the browser) |
| `cgi/api.cgi` | API, Python standard library only |
| `archive/bf990.db` | SQLite database, created on first use; not in Git, not served |
| `scripts/fix-permissions.sh` | Run after adding or replacing files, see [PERMISSIONS.md](PERMISSIONS.md) |
| `tests/` | `python3 -m unittest discover -s web-app-bf990/tests` |
| [server.conf](server.conf) | Apache directory settings |

`AI/`, `archive/`, `scripts/` and `tests/` are closed to browsers by `.htaccess`, which needs `AllowOverride All`.

## API

- `GET cgi/api.cgi?status=1` → `{"app": "bf990-web", "readings": N}`
- `GET cgi/api.cgi` → time of the last upload and all daily values per user
- `GET cgi/api.cgi?backup=1` → zip in the app's backup format (`Backup.java`), linked at the bottom of the page and used by **Restore from web page** in the app
- `POST cgi/api.cgi` with `application/json`:
  `{"format": "bf990-upload", "version": 1, "readings": [{"user", "day", "weight", "body"}]}`; `weight` and `body` are the raw scale packets in hex, `body` may be null. Reply: `{"ok": true, "accepted": N}`.

The server decodes the raw packets itself, with the same rules as `Measurements.java`, and keeps raw and decoded values. It keeps one reading per user and day; the later one wins. A batch is stored completely or not at all, and sending it twice is harmless. All daily values are kept; the weekly and monthly averages are calculated in the browser as in `HistoryStore.java`. If one of these rules changes in the app, change it here too.

## App side

- `UploadService.java` is a system job that needs Wi-Fi and survives a restart of the phone. It is scheduled after a measurement, a restore, saving the address, and at app start if something is waiting.
- **Save and send now** sends directly over the phone's current connection and shows the result; if that fails, the job takes over.
- The job accepts a VPN over Wi-Fi. Android excludes VPNs by default, and the job would then wait forever.
- If Wi-Fi is on but the page is not reached (for example on another network), it tries again after about 30 minutes; Android may delay this. The app does not have to be open.
- The table `uploads` in the app database holds a copy of each reading as acknowledged by the server. Readings without an identical copy are waiting, so a later reading of the same day is sent again.
- The app asks for the status first and sends readings only to a BF990 page. If the page reports an empty archive, or the address changes, everything is sent again.
- Upload is off until an address is set. All scale users stored on the phone are sent, as in a backup. Names, birth dates and passwords are not sent.

## Browser cache

`.htaccess` tells browsers to check for new files on every visit (needs `mod_headers`). In case that module is missing, also raise the number in `timeline.js?v=N` in `index.html` when the script changes.

## Known problem

`socket failed: EPERM` means Android blocks all network access of the app. GrapheneOS has a **Network** permission per app that can be off after an update from a version without upload. Allow it under App info → Permissions.

## Restoring a phone

1. Install the app. On GrapheneOS, allow its Network permission.
2. Settings → Web upload: enter the address and tap **Save and send now**.
3. Settings → Backup: tap **Restore from web page** and confirm the import.
4. Set up the scale user again; the backup contains no settings.

As with a file, restoring merges: nothing is deleted, and the later measurement of a day wins.

## Limits

There is no login, and plain HTTP is not encrypted: anyone who can reach the page can read the values and add new ones.
