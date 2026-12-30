#!/usr/bin/python3
"""BF990 web timeline API (Python 3.6+, standard library only).

GET  api.cgi            all daily values and the time of the last upload
GET  api.cgi?status=1   identification and number of stored readings
GET  api.cgi?backup=1   zip file in the backup format of the Android app (Backup.java)
POST api.cgi            {"format": "bf990-upload", "version": 1, "readings":
                         [{"user": 1, "day": "2026-01-31", "weight": hex, "body": hex or null}]}

A batch is stored completely or not at all. Repeating a batch is harmless.
"""
import csv
import io
import json
import os
import sqlite3
import sys
import zipfile
from contextlib import closing
from datetime import datetime, timezone

APP = "bf990-web"
MAX_BODY = 4 * 1024 * 1024
ARCHIVE = os.environ.get("BF990_ARCHIVE") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "archive")
SCHEMA = """
CREATE TABLE IF NOT EXISTS readings(
    user INTEGER NOT NULL, day TEXT NOT NULL, time TEXT NOT NULL,
    weight REAL NOT NULL, bmi REAL NOT NULL, fat REAL, water REAL, muscle REAL,
    weight_raw BLOB NOT NULL, body_raw BLOB, received TEXT NOT NULL,
    PRIMARY KEY(user, day));
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
"""


class Rejected(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def u16(data, pos):
    return data[pos] | data[pos + 1] << 8


def decode(item):
    """Decodes the raw packets exactly like Measurements.java in the Android app."""
    weight = bytes.fromhex(item["weight"])
    body = None if item.get("body") is None else bytes.fromhex(item["body"])
    if len(weight) != 15 or weight[0] != 0x0E:
        raise ValueError("unsupported weight packet")
    time = datetime(u16(weight, 3), *weight[5:10])
    user, kg = weight[10], u16(weight, 1) * 0.005
    if not 1 <= user <= 254:
        raise ValueError("invalid user")
    if item["user"] != user or item["day"] != time.strftime("%Y-%m-%d"):
        raise ValueError("user or day does not match the packet")
    fat = water = muscle = None
    if body is not None:
        if len(body) != 14 or u16(body, 0) != 0x0398:
            raise ValueError("unsupported body packet")
        # The scale sends 0 for a value it could not measure, sometimes with other fields filled.
        fat, muscle = u16(body, 2) * 0.1 or None, u16(body, 6) * 0.1 or None
        if kg > 0:
            water = u16(body, 10) * 0.005 / kg * 100 or None
    return (user, item["day"], time.isoformat(), kg, u16(weight, 11) * 0.1,
            fat, water, muscle, weight, body)


def connect():
    db = sqlite3.connect(os.path.join(ARCHIVE, "bf990.db"), timeout=15)
    db.executescript(SCHEMA)
    return db


def store(payload):
    if not isinstance(payload, dict) or payload.get("format") != "bf990-upload" or payload.get("version") != 1:
        raise Rejected("400 Bad Request", "unknown upload format")
    try:
        rows = [decode(item) for item in payload["readings"]]
    except (KeyError, TypeError, ValueError) as error:
        raise Rejected("400 Bad Request", "invalid reading: %s" % error)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with closing(connect()) as db, db:
        db.execute("BEGIN IMMEDIATE")
        for row in rows:
            old = db.execute("SELECT time, body_raw FROM readings WHERE user=? AND day=?", row[:2]).fetchone()
            # The later reading of a day wins; the same reading may gain its body values.
            if old is None or row[2] > old[0] or (row[2] == old[0] and (row[9] is not None or old[1] is None)):
                db.execute("INSERT OR REPLACE INTO readings VALUES(?,?,?,?,?,?,?,?,?,?,?)", row + (now,))
        if rows:
            db.execute("INSERT OR REPLACE INTO meta VALUES('last_upload', ?)", (now,))
    return {"app": APP, "ok": True, "accepted": len(rows)}


def load(status_only):
    with closing(connect()) as db:
        if status_only:
            return {"app": APP, "readings": db.execute("SELECT COUNT(*) FROM readings").fetchone()[0]}
        last = db.execute("SELECT value FROM meta WHERE key='last_upload'").fetchone()
        users = {}
        # NULLIF: rows stored before 2026-12-30 may hold 0 for values that were not measured.
        for row in db.execute("SELECT user, day, weight, bmi, NULLIF(fat, 0), NULLIF(water, 0), NULLIF(muscle, 0)"
                              " FROM readings ORDER BY user, day"):
            users.setdefault(str(row[0]), []).append(
                [row[1]] + [None if v is None else round(v, 3) for v in row[2:]])
        return {"app": APP, "last_upload": last and last[0], "users": users}


def backup():
    with closing(connect()) as db:
        rows = db.execute("SELECT user, day, time, weight, bmi, NULLIF(fat, 0), NULLIF(water, 0), NULLIF(muscle, 0),"
                          " weight_raw, body_raw FROM readings ORDER BY user, day").fetchall()
    table = io.StringIO()
    out = csv.writer(table, lineterminator="\n")
    out.writerow(["user", "time", "weight_kg", "bmi", "fat_pct", "water_pct", "muscle_pct"])
    for r in rows:
        out.writerow([r[0], r[2], "%.3f" % r[3]] + ["" if v is None else "%.1f" % v for v in r[4:8]])
    manifest = {"format": "bf990-backup", "version": 1, "created": datetime.now(timezone.utc).isoformat(),
                "app_version": "web", "readings": len(rows), "users": sorted({r[0] for r in rows})}
    raw = {"readings": [{"user": r[0], "day": r[1], "weight": r[8].hex(), "body": r[9] and r[9].hex()} for r in rows]}
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("manifest.json", json.dumps(manifest, indent=2))
        archive.writestr("raw.json", json.dumps(raw, indent=1))
        archive.writestr("measurements.csv", table.getvalue())
    return data.getvalue()


def handle():
    method = os.environ.get("REQUEST_METHOD", "GET")
    if method == "GET":
        query = os.environ.get("QUERY_STRING", "").split("&")
        return backup() if "backup=1" in query else load("status=1" in query)
    if method != "POST":
        raise Rejected("405 Method Not Allowed", "use GET or POST")
    # Browsers cannot send this type from a foreign page without permission.
    if os.environ.get("CONTENT_TYPE", "").split(";")[0].strip().lower() != "application/json":
        raise Rejected("415 Unsupported Media Type", "application/json required")
    try:
        length = int(os.environ.get("CONTENT_LENGTH") or 0)
    except ValueError:
        length = 0
    if not 0 < length <= MAX_BODY:
        raise Rejected("413 Payload Too Large", "missing or excessive content length")
    try:
        payload = json.loads(sys.stdin.buffer.read(length).decode("utf-8"))
    except ValueError:
        raise Rejected("400 Bad Request", "invalid JSON")
    return store(payload)


def main():
    status = "200 OK"
    try:
        result = handle()
    except Rejected as error:
        status, result = error.status, {"app": APP, "ok": False, "error": str(error)}
    except (sqlite3.Error, OSError) as error:
        print("bf990 api: %s" % error, file=sys.stderr)
        status, result = "500 Internal Server Error", {"app": APP, "ok": False, "error": "storage error: %s" % error}
    if isinstance(result, bytes):
        kind = ("application/zip\r\nContent-Disposition: attachment; filename=\"bf990-backup-%s.zip\""
                % datetime.now().strftime("%Y-%m-%d"))
    else:
        kind, result = "application/json; charset=utf-8", json.dumps(result).encode() + b"\n"
    sys.stdout.buffer.write(("Status: %s\r\nContent-Type: %s\r\nContent-Length: %d\r\nCache-Control: no-store\r\n\r\n"
                             % (status, kind, len(result))).encode() + result)


if __name__ == "__main__":
    main()
