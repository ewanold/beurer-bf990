"""Run: python3 -m unittest discover -s web-app-bf990/tests  (synthetic data only)"""
import json
import io
import os
import sqlite3
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile
from contextlib import closing

API = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cgi", "api.cgi")


def reading(user=1, day=(2026, 1, 31), hour=7, kg=70.0, body=True):
    weight = struct.pack("<BHHBBBBBBHH", 0x0E, round(kg / 0.005), day[0], day[1], day[2], hour, 0, 0, user, 235, 0)
    packet = struct.pack("<HHHHHHH", 0x0398, 190, 0, 406, 0, 8224, 0).hex() if body else None
    return {"user": user, "day": "%04d-%02d-%02d" % day, "weight": weight.hex(), "body": packet}


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def call(self, *args, **kw):
        status, body = self.fetch(*args, **kw)
        return status, json.loads(body.decode())

    def fetch(self, method="GET", query="", raw=b"", content_type="application/json"):
        env = dict(os.environ, BF990_ARCHIVE=self.dir.name, REQUEST_METHOD=method, QUERY_STRING=query,
                   CONTENT_TYPE=content_type, CONTENT_LENGTH=str(len(raw)))
        out = subprocess.run([sys.executable, API], input=raw, env=env, stdout=subprocess.PIPE, check=True).stdout
        head, body = out.split(b"\r\n\r\n", 1)
        return int(head.split()[1]), body

    def post(self, *readings, **kw):
        payload = {"format": "bf990-upload", "version": 1, "readings": list(readings)}
        return self.call("POST", raw=json.dumps(payload).encode(), **kw)

    def test_store_and_load(self):
        self.assertEqual(self.call(query="status=1"), (200, {"app": "bf990-web", "readings": 0}))
        self.assertIsNone(self.call()[1]["last_upload"])
        self.assertEqual(self.post(reading(), reading(user=2))[1]["accepted"], 2)
        data = self.call()[1]
        self.assertEqual(data["users"]["1"], [["2026-01-31", 70.0, 23.5, 19.0, 58.743, 40.6]])
        self.assertIn("2", data["users"])
        self.assertTrue(data["last_upload"].endswith("Z"))

    def test_repeat_and_later_reading(self):
        self.post(reading(kg=70))
        self.post(reading(kg=70))
        self.post(reading(hour=9, kg=71))
        self.post(reading(hour=8, kg=69))
        self.assertEqual([r[1] for r in self.call()[1]["users"]["1"]], [71.0])

    def test_body_values_arrive_later(self):
        self.post(reading(body=False))
        self.assertIsNone(self.call()[1]["users"]["1"][0][3])
        self.post(reading())
        self.post(reading(body=False))
        self.assertEqual(self.call()[1]["users"]["1"][0][3], 19.0)

    def test_zero_body_values_are_missing(self):
        item = reading()
        item["body"] = "9803000000100000000000000000"
        self.post(item, reading(day=(2026, 2, 1)))
        with closing(sqlite3.connect(os.path.join(self.dir.name, "bf990.db"))) as db, db:
            self.assertEqual(db.execute("SELECT fat, water, muscle FROM readings WHERE day='2026-01-31'").fetchone(),
                             (None, None, None))
            db.execute("UPDATE readings SET fat=0, water=0, muscle=0 WHERE day='2026-02-01'")
        self.assertEqual([r[1:] for r in self.call()[1]["users"]["1"]], [[70.0, 23.5, None, None, None]] * 2)

    def test_backup_can_be_uploaded_again(self):
        items = [reading(), reading(day=(2026, 2, 1), body=False), reading(user=2)]
        self.post(*items)
        archive = zipfile.ZipFile(io.BytesIO(self.fetch(query="backup=1")[1]))
        manifest = json.loads(archive.read("manifest.json").decode())
        self.assertEqual((manifest["format"], manifest["version"], manifest["readings"], manifest["users"]),
                         ("bf990-backup", 1, 3, [1, 2]))
        self.assertEqual(json.loads(archive.read("raw.json").decode())["readings"], items)
        self.assertEqual(archive.read("measurements.csv").decode().splitlines()[1:3],
                         ["1,2026-01-31T07:00:00,70.000,23.5,19.0,58.7,40.6", "1,2026-02-01T07:00:00,70.000,23.5,,,"])

    def test_invalid_batch_stores_nothing(self):
        bad = dict(reading(day=(2026, 2, 1)), day="2026-02-02")
        self.assertEqual(self.post(reading(), bad)[0], 400)
        self.assertEqual(self.post(reading(user=255))[0], 400)
        self.assertEqual(self.call("POST", raw=b"[]")[0], 400)
        self.assertEqual(self.call("POST", raw=b"{")[0], 400)
        self.assertEqual(self.call(query="status=1")[1]["readings"], 0)

    def test_request_limits(self):
        self.assertEqual(self.post(reading(), content_type="text/plain")[0], 415)
        self.assertEqual(self.call("POST")[0], 413)
        self.assertEqual(self.call("DELETE")[0], 405)


if __name__ == "__main__":
    unittest.main()
