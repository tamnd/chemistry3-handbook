#!/usr/bin/env python3
"""Mercury pushed into a porous solid and let out again: get the source and check the numbers.

usage:
  python fetch.py           get the archive of the record, check its sum and compare its table with extract/
  python fetch.py --check   check extract/ without the network

The sum of the archive stands in SHA256SUMS. The archive is opened in memory, and nothing of it is written to the disk.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = "https://zenodo.org/records/24588409/files/%s?download=1"
NAME = "Bazaikin_et_al_2026_114373_Figure_Data.zip"
TABLE = "data/experimental_porogram/mercury_intrusion_extrusion.csv"


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {line.split("  ", 1)[1].strip(): line.split("  ", 1)[0] for line in f if line.strip()}


def extract():
    with open(os.path.join(HERE, "extract", "porogram.csv"), "rb") as f:
        return f.read()


def fetch():
    with urllib.request.urlopen(RECORD % NAME, timeout=60) as answer:
        data = answer.read()
    if hashlib.sha256(data).hexdigest() != sums()["record.zip"]:
        print("fault: another sum than in SHA256SUMS: the archive of the record")
        return 1
    with zipfile.ZipFile(io.BytesIO(data)) as box:
        inside = [n for n in box.namelist() if n.endswith(TABLE)]
        same = len(inside) == 1 and box.read(inside[0]) == extract()
    print("same table as in extract" if same else "fault: another table than in extract")
    return 0 if same else 1


def check():
    faults = 0
    data = extract()
    if hashlib.sha256(data).hexdigest() != sums()["extract/porogram.csv"]:
        faults += 1
        print("fault: another sum than in SHA256SUMS: extract/porogram.csv")
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8"))))
    way = {b: [(float(r["pressure_MPa"]), float(r["specific_volume_mL_per_g"])) for r in rows if r["branch"] == b] for b in ("intrusion", "extrusion")}
    up, down = way["intrusion"], way["extrusion"]
    if len(up) != 53 or len(down) != 30 or up != sorted(up) or down != sorted(down, reverse=True):
        faults += 1
        print("fault: another number of points or a wrong order")
    print(f"{len(up)} points in, {len(down)} out; full at {max(v for _, v in down):.3f} mL/g; at {down[-1][0]:.3f} MPa on the way back {down[-1][1]:.3f} mL/g are left")
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)
