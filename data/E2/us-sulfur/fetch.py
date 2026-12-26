#!/usr/bin/env python3
"""Sulfur dioxide and nitrogen oxides that people and fires in the United States gave to the air, 1970 to 2025.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the file into DIR, compare it with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://www.epa.gov/air-emissions-inventories/air-pollutant-emissions-trends-data, public domain. Date of the first download: 2026-12-24.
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
NAME = "national_tier1_caps_04sep2026.xlsx"
URL = "https://www.epa.gov/system/files/other-files/2026-09/" + NAME
TON = 0.90718474
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def sheet(path, name):
    """The rows of the sheet with this name, as lists of texts."""
    n = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    link = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in s.iter(n + "t")) for s in ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        wanted = [s.get(link) for s in ElementTree.fromstring(z.read("xl/workbook.xml")).iter(n + "sheet") if s.get("name") == name][0]
        parts = ElementTree.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        target = [r.get("Target") for r in parts if r.get("Id") == wanted][0]
        out = []
        for row in ElementTree.fromstring(z.read("xl/" + target.lstrip("/").removeprefix("xl/"))).iter(n + "row"):
            line = []
            for c in row.iter(n + "c"):
                k = 0
                for a in re.match("[A-Z]+", c.get("r")).group():
                    k = 26 * k + ord(a) - 64
                line += [""] * (k - len(line))
                v = c.find(n + "v")
                if v is not None:
                    line[k - 1] = words[int(v.text)] if c.get("t") == "s" else v.text
            out.append(line)
    return out


def total(path, name):
    rows = sheet(path, name)
    years = [r for r in rows if r and r[0] == "Source Category"][0][1:]
    values = [r for r in rows if r and r[0] == "Total"][0][1:]
    return {int(float(y)): float(v) for y, v in zip(years, values) if y and v}


def make(folder):
    path = os.path.join(folder, NAME)
    so2, nox = total(path, "SO2"), total(path, "NOX")
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(["year", "so2_thousand_short_tons", "nox_thousand_short_tons", "so2_million_tonnes", "nox_million_tonnes"])
    for y in sorted(so2):
        w.writerow([y, "%.0f" % so2[y], "%.0f" % nox[y], "%.2f" % (so2[y] * TON / 1000), "%.2f" % (nox[y] * TON / 1000)])
    return text.getvalue()


def check():
    with open(os.path.join(HERE, "extract", "so2-nox.csv"), newline="", encoding="utf-8") as f:
        rows = {int(r["year"]): r for r in csv.DictReader(f)}
    if len(rows) != 40 or min(rows) != 1970 or max(rows) != 2025:
        fault("years")
    for y, want in ((1970, 28.32), (1985, 21.14), (2024, 1.43)):
        if abs(float(rows[y]["so2_million_tonnes"]) - want) > 0.011:
            fault("SO2 of %d is %s" % (y, rows[y]["so2_million_tonnes"]))
    for r in rows.values():
        if abs(float(r["so2_thousand_short_tons"]) * TON / 1000 - float(r["so2_million_tonnes"])) > 0.006:
            fault("the units of " + r["year"])


def main(args):
    write = "--write" in args
    rest = [a for a in args if not a.startswith("--")]
    if rest:
        os.makedirs(rest[0], exist_ok=True)
        path = os.path.join(rest[0], NAME)
        if not os.path.exists(path):
            ask = urllib.request.Request(URL, headers={"User-Agent": "handbook-reader/1.0"})
            with urllib.request.urlopen(ask, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            print(hashlib.sha256(f.read()).hexdigest() + "  " + NAME)
        text, out = make(rest[0]), os.path.join(HERE, "extract", "so2-nox.csv")
        if write:
            with open(out, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        elif open(out, encoding="utf-8", newline="").read() != text:
            fault("the extract differs from the source")
    check()
    print("%d faults" % len(faults))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
