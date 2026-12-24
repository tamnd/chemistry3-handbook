#!/usr/bin/env python3
"""Indigo of the plant from 1894 to 1926: land and crop in India, and what two other sources say.

usage:
  python fetch.py --check     check the tables, without the network
  python fetch.py FOLDER      get the text of the scans into FOLDER, and compare it with the text that was read
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ITEMS = ["india.history.resource.108513", "india.history.resource.108514", "india.history.resource.108515"]
SOURCES = {i + "_hocr_searchtext.txt.gz": i for i in ITEMS}
SOURCES["britishcoaltarin00gardrich_djvu.txt"] = "britishcoaltarin00gardrich"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("land-and-crop")
    years = [int(r["season"][:4]) for r in rows]
    if years != list(range(1894, 1926)):
        fault("the seasons are not 1894-95 to 1925-26, each of them once")
    for r in rows:
        pounds = int(r["cwt"]) * 112 / int(r["acres"])
        if not 11 < pounds < 25:
            fault(f"{r['season']}: {pounds:.1f} lb from one acre is outside the range of the other seasons")
    parts = {}
    for r in table("provinces"):
        a, c = parts.get(r["season"], (0, 0))
        parts[r["season"]] = a + int(r["acres"]), c + int(r["cwt"])
    for r in rows:
        if r["season"] in parts:
            a, c = parts[r["season"]]
            if (a, c) != (int(r["acres"]), int(r["cwt"])):
                fault(f"{r['season']}: the provinces add up to {a} acres and {c} cwt, and the table prints {r['acres']} and {r['cwt']}")
    print(f"{len(rows)} seasons, and {len(parts)} of them with the provinces; {len(table('other-sources'))} numbers of other sources")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, item in SOURCES.items():
        url = f"https://archive.org/download/{item}/{name}"
        ask = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        data = urllib.request.urlopen(ask, timeout=600).read()
        with open(os.path.join(out, name), "wb") as f:
            f.write(data)
        if hashlib.sha256(data).hexdigest() != want[name]:
            print(f"{name} is not the file that was read on 2026-12-24; compare the numbers by eye")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
