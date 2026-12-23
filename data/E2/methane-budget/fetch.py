#!/usr/bin/env python3
"""The global budget of methane, Table 3 of Saunois and colleagues 2025: its rows from below and from above, for three periods.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the table into DIR, compare it with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://doi.org/10.5194/essd-17-1873-2025, licence CC BY 4.0. Date of the first download: 2026-12-24.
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

NAME = "essd-17-1873-2025-t03.xlsx"
URL = "https://essd.copernicus.org/articles/17/1873/2025/" + NAME
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract", "budget.csv")
# our name of the row, its kind, the first words of the row of the table, which number of the cell, which row with these words
ROWS = [
    ("wetlands_lakes_rivers", "source", "Combined wetlands", 0, 0),
    ("other_natural", "source", "Other natural sources", 0, 0),
    ("natural", "part-sum", "Total natural", 0, 0),
    ("farming_waste", "source", "Agriculture and waste", 0, 0),
    ("animals", "detail", "Livestock", 0, 0),
    ("rice", "detail", "Livestock", 1, 0),
    ("landfills_waste", "detail", "Landfills", 0, 0),
    ("fossil_fuels", "source", "Fossil fuels", 0, 0),
    ("burning", "source", "Biomass and biofuel", 0, 0),
    ("people", "part-sum", "Total direct", 0, 0),
    ("destroyed_in_air", "sink", "Total chemical loss", 0, 0),
    ("soils", "sink", "Soil uptake", 0, 0),
    ("sources", "sum", "Total sources", 0, 0),
    ("sinks", "sum", "Total sinks", 0, 0),
    ("growth", "measured", "Atmospheric growth", 0, 0),
]
PERIODS = (("2000-2009", 3), ("2010-2019", 5), ("2020", 7))          # the column of "from below"; "from above" is the next one
GROUPS = ("wetlands_lakes_rivers", "other_natural", "farming_waste", "fossil_fuels", "burning")
VALUE = re.compile("([0-9]+(?:\\.[0-9]+)?)[a-z]*\\s*\\[\\s*([0-9]+(?:\\.[0-9]+)?)\\s*[\u2013-]\\s*([0-9]+(?:\\.[0-9]+)?)\\s*\\]")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def cells(path):
    """The rows of the sheet, each a list of texts."""
    n = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in s.iter(n + "t")) for s in ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        out = []
        for row in ElementTree.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(n + "row"):
            line = {}
            for c in row.iter(n + "c"):
                v = c.find(n + "v")
                column = 0
                for letter in re.match("[A-Z]+", c.get("r")).group():
                    column = 26 * column + ord(letter) - 64
                line[column - 1] = "" if v is None else words[int(v.text)] if c.get("t") == "s" else v.text
            out.append([line.get(k, "") for k in range(9)])
    return out


def extract(path):
    table = cells(path)
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["period", "row", "kind", "way", "mean_Tg_per_year", "low_Tg_per_year", "high_Tg_per_year"])
    for period, column in PERIODS:
        for name, kind, start, number, which in ROWS:
            row = [r for r in table if r[0].strip().startswith(start)][which]
            for way, k in (("below", column), ("above", column + 1)):
                found = VALUE.findall(row[k])
                if number < len(found):
                    w.writerow([period, name, kind, way, *found[number]])
    return f.getvalue()


def read():
    """{(period, row, way): (mean, low, high)}"""
    with open(EXTRACT, newline="", encoding="utf-8") as f:
        return {(r["period"], r["row"], r["way"]): tuple(float(r[k + "_Tg_per_year"]) for k in ("mean", "low", "high")) for r in csv.DictReader(f)}


def check():
    v = read()
    for key, (mean, low, high) in v.items():
        if not low <= mean <= high:
            fault(f"{key}: the mean {mean} is outside of its range")
    for period, _ in PERIODS:
        for way in ("below", "above"):
            total, parts = v[period, "sources", way][0], sum(v[period, g, way][0] for g in GROUPS)
            if abs(total - parts) > 5:                   # each row is rounded and is a mean of its own set of studies
                fault(f"{period}, from {way}: the groups give {parts:g}, and the printed sum is {total:g}")
            both = v[period, "destroyed_in_air", way][0] + v[period, "soils", way][0]
            if abs(both - v[period, "sinks", way][0]) > 2:
                fault(f"{period}, from {way}: the sinks give {both:g}")
            print(f"{period}, from {way}: sources {total:g} (groups {parts:g}), sinks {v[period, 'sinks', way][0]:g}, difference {total - v[period, 'sinks', way][0]:g}")
    if len(v) != 78:
        fault(f"{len(v)} values and not 78")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want.get(NAME):
            fault(NAME + " is not the file that we read")
            return
    text = extract(path)
    if write:
        with open(EXTRACT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(EXTRACT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract does not come from this table")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
