"""Fetch the table of lead in the blood of children and compare it with our copy.

Source: US Environmental Protection Agency, America's Children and the Environment, Indicator B1, "Lead in children ages 1 to 5
years: Median and 95th percentile concentrations in blood, 1976-2020". The measurements are those of the National Health and
Nutrition Examination Survey of the US National Center for Health Statistics.

usage:
  python3 -I fetch.py DIR      download the sheet to DIR, check its sum and compare each cell with extract/children.csv
  python3 -I fetch.py --check  check the numbers of the chapter only, without the network

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "b1.xlsx"
URL = "https://www.epa.gov/system/files/documents/2025-12/b1.xlsx"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read():
    with open(os.path.join(HERE, "extract", "children.csv"), encoding="utf-8") as f:
        return [(int(r["first_year"]), int(r["last_year"]), float(r["median_ug_dL"]), float(r["p95_ug_dL"]))
                for r in csv.DictReader(f)]


def sheet(path):
    """The rows of the first sheet that begin with two years and have two numbers."""
    with zipfile.ZipFile(path) as z:
        strings = z.read("xl/sharedStrings.xml").decode()
        words = [html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", x))) for x in re.findall(r"(?s)<si>(.*?)</si>", strings)]
        text = z.read("xl/worksheets/sheet1.xml").decode()
    out = []
    for row in re.findall(r"(?s)<row[^>]*>(.*?)</row>", text):
        cells = []
        for how, body in re.findall(r"(?s)<c ([^>]*?)(?:/>|>(.*?)</c>)", row):
            v = re.search(r"<v>([^<]*)</v>", body or "")
            if v:
                cells.append(words[int(v[1])] if 't="s"' in how else v[1])
        years = re.match(r"(\d{4}) ?- ?(\d{4})", cells[0]) if len(cells) == 3 else None
        if years and re.match(r"[\d.]+$", cells[1]):
            out.append((int(years[1]), int(years[2]), round(float(cells[2]), 3), round(float(cells[1]), 3)))
    return sorted(out)


def check():
    rows = read()
    first, last = rows[0], rows[-1]
    if round(first[2] / last[2]) != 25 or round(first[3] / last[3]) != 14:
        fault("the chapter says that the median fell 25 times and the 95th percentile 14 times")
    if round(100 * (1 - rows[1][2] / first[2])) != 77:
        fault("the chapter says that the median fell by 77 percent between the first two surveys")
    print(f"{len(rows)} surveys were checked")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3 data check"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want[NAME]:
        fault("the sheet has another sum than on the first day")
    if sheet(path) != read():
        fault("a cell of the sheet is not in extract/children.csv")
    print(NAME, got)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
