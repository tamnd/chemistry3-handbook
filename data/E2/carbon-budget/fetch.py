#!/usr/bin/env python3
"""The Global Carbon Budget 2025: what was given out and where it went, by decades and summed over the years.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the two tables into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://doi.org/10.5194/essd-18-3211-2026, tables 7 and 8, licence CC BY 4.0. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import zipfile
from xml.etree import ElementTree

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://essd.copernicus.org/articles/18/3211/2026/essd-18-3211-2026-"
TABLES = {"by-decade.csv": ("t07.xlsx", ["1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2015-2024", "2024"], "GtC_per_year"),
          "summed.csv": ("t08.xlsx", ["1750-2024", "1850-2014", "1850-2024", "1960-2024"], "GtC")}
ROWS = [("fossil", "in", "Fossil CO2"), ("land_use", "in", "Land-use"), ("air", "out", "Growth rate"), ("sea", "out", "Ocean sink"),
        ("land", "out", "Terrestrial sink"), ("gap", "gap", "BIM")]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def cells(path):
    """The rows of the first sheet, each a list of texts."""
    n = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in s.iter(n + "t")) for s in ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        out = []
        for row in ElementTree.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(n + "row"):
            line = [""] * 12
            for c in row.iter(n + "c"):
                v = c.find(n + "v")
                if v is not None:
                    line[ord(c.get("r")[0]) - 65] = words[int(v.text)] if c.get("t") == "s" else v.text
            out.append(line)
    return out


def make(path, periods, unit):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["period", "row", "side", unit, "plus_minus"])
    table = cells(path)
    for name, side, start in ROWS:
        row = next(r for r in table if any(x.strip().startswith(start) for x in r[:2]))
        first = next(k for k in (0, 1) if row[k].strip().startswith(start)) + 1
        for period, value in zip(periods, row[first:], strict=False):
            mean, _, error = value.replace("\u2212", "-").partition("\u00b1")
            w.writerow([period, name, side, re.sub("[^0-9.-]", "", mean), error.strip()])
    return out.getvalue()


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [(r["period"], r["row"], float(r.get("GtC_per_year") or r.get("GtC"))) for r in csv.DictReader(f)]


def check():
    for name, slack in (("by-decade.csv", 0.21), ("summed.csv", 11)):
        rows = read(name)
        for period in dict.fromkeys(p for p, _, _ in rows):
            v = {r: x for p, r, x in rows if p == period}
            gap = v["fossil"] + v["land_use"] - v["air"] - v["sea"] - v["land"]
            if abs(gap - v["gap"]) > slack:
                fault(f"{period}: the rows leave {gap:.1f} and the table says {v['gap']}")
    v = {r: x for p, r, x in read("by-decade.csv") if p == "2015-2024"}
    given = v["fossil"] + v["land_use"]
    print(f"2015 to 2024: {given:.1f} GtC a year given out, {100 * v['air'] / given:.0f} percent of it stayed in the air")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    want = {}
    if os.path.exists(os.path.join(HERE, "SHA256SUMS")):
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            want = dict(reversed(line.split(None, 1)) for line in f.read().splitlines())
    for name, (table, periods, unit) in TABLES.items():
        file = "essd-18-3211-2026-" + table
        path = os.path.join(out, file)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + table, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if file in want and hashlib.sha256(f.read()).hexdigest() != want[file]:
                print(f"{file}: the file has changed since our download")
        text, here = make(path, periods, unit), os.path.join(HERE, "extract", name)
        if write:
            os.makedirs(os.path.dirname(here), exist_ok=True)
            with open(here, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(here, encoding="utf-8", newline="") as f:
            if f.read() != text:
                fault(f"{name}: the extract is not the table of the source")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or len(args) > 2 or (len(args) == 2 and args[0] != "--write"):
        sys.exit(__doc__)
    if args[0] != "--check":
        fetch(args[-1], args[0] == "--write")
    check()
    sys.exit(1 if faults else 0)
