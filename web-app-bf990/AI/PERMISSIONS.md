# Server permissions

Applies when Apache serves this folder through a symlink into a private Samba home. Paths below are examples.

```
/srv/www/sonne/htdocs/bf990 -> /path/to/share/2_Dokumente/00_src/beurer-bf990/web-app-bf990
```

## Parent folders: one-time setup, as root on the server

Apache needs `x` (pass through) on **every** folder of the target path, not only on the last one; otherwise it answers 403. A POSIX ACL gives this to the Apache user alone:

```bash
P=/path/to/share/2_Dokumente/00_src/beurer-bf990
setfacl -m u:wwwrun:x /path/to/share /path/to/share/2_Dokumente /path/to/share/2_Dokumente/00_src "$P"
sudo -u wwwrun cat /srv/www/sonne/htdocs/bf990/index.html    # test
namei -l /srv/www/sonne/htdocs/bf990/index.html              # shows a blocking folder
```

Apache must also be allowed to follow the link (`Options +FollowSymLinks`), run CGI scripts (`Options +ExecCGI`, handler for `.cgi`) and read `.htaccess` (`AllowOverride All`). See [server.conf](server.conf).

## How to see it

- On the server, `ls -ld` shows a `+` after the mode, only on folders that have an ACL: the parents, and `archive/`. The web folder itself has normal `r-x` for others and no `+`.
- `getfacl FOLDER` lists `user:wwwrun:--x`. The group bits in `ls` then show the ACL mask, not the group's rights.
- On a PC, the Samba mount shows invented permissions (all `755`) and never a `+`. Use `getcifsacl FILE` there.

## Pitfalls

- `chmod` on a parent folder can reset the mask to `---`, and the 403 comes back. Run `setfacl` again.
- `tar` keeps ACLs only with `--acls`, `rsync` only with `-A`. Set them again after a restore.
- Undo: `setfacl -x u:wwwrun FOLDER`.

## Files in this folder: after every added or replaced file

Files written over Samba get mode `0600`, so Apache answers 403 (or 500 for a CGI script). This also happens when an editor or Git replaces an existing file. Run:

```bash
bash web-app-bf990/scripts/fix-permissions.sh
```

It works on the server and over the share (there with `setcifsacl`, package `cifs-utils`). It makes the web files readable and lets the Apache user write to `archive/`. Set `WEB_UID` if that user is not 30.
