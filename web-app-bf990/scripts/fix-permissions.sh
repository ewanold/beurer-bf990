#!/usr/bin/env bash
# Makes the web files readable for Apache and archive/ writable for its user.
# Works on the server itself and from a PC over the Samba share, where plain chmod has no effect.
# Run it after adding files or after a Git checkout. See ../AI/PERMISSIONS.md.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
web_uid="${WEB_UID:-30}"   # wwwrun on openSUSE

if [[ "$(stat -f -c %T .)" =~ ^(smb2|cifs)$ ]]; then
    command -v setcifsacl >/dev/null || { echo "setcifsacl not found (package cifs-utils)" >&2; exit 1; }
    # Database files in archive/ belong to the Apache user and are left alone.
    find . \( -path './archive/*' ! -name .htaccess \) -prune -o -print0 |
        xargs -0 -n1 setcifsacl -M "ACL:S-1-1-0:ALLOWED/0x0/READ"
    entry="ACL:S-1-22-1-$web_uid:ALLOWED/0x0/FULL"
    getcifsacl archive 2>/dev/null | grep -qF "$entry" || setcifsacl -a "$entry" archive
else
    find . \( -path './archive/*' ! -name .htaccess \) -prune -o -print0 | xargs -0 chmod u=rwX,go=rX
    chmod 755 cgi/api.cgi
    setfacl -m "u:$web_uid:rwx" archive
fi
echo "Permissions set."
