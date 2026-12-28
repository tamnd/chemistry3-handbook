#!/usr/bin/env python3
"""How much heat melts benzoic acid, and at which temperature: ten values and four triple points of one page.

usage:
  python3 -I fetch.py DIR       get the pages into DIR, look for the numbers in them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C65850&Mask=4"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def page(folder, name, url):
    """The words of a page without its tags, from DIR or from the network."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        ask = urllib.request.Request(url, headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))


def check():
    heats, points = rows("extract", "melting-heats.csv"), rows("extract", "triple-points.csv")
    if (len(heats), len(points)) != (10, 4):
        fault("there are not ten heats and four triple points")
    for r in heats:
        if not 16 < float(r["kj_per_mol"]) < 18.5 or not 394 < float(r["kelvin"]) < 397:
            fault(f"{r['first_author']} {r['year']}: a number is far from all others")
    for r in points:
        if abs(float(r["kelvin"]) - 395.52) > float(r["uncertainty_k"]):
            fault(f"{r['first_author']} {r['year']}: the triple point is not 395.52 K")
    careful = [float(r["kj_per_mol"]) for r in heats if r["way"] == "careful calorimeter"]
    for r in heats:
        if r["way"] == "two pans" and not 0.03 < 1 - float(r["kj_per_mol"]) / min(careful) < 0.07:
            fault(f"{r['first_author']} {r['year']}: not 4 to 6 percent below the careful values")


def look(folder):
    text = page(folder, "benzoic.html", PAGE)
    for r in rows("extract", "melting-heats.csv"):
        if not re.search(re.escape(r["kj_per_mol"]) + r"\s+" + re.escape(r["kelvin"]) + r".{0,40}" + r["first_author"] + r"[^0-9]{0,40}" + r["year"], text):
            fault(f"{r['first_author']} {r['year']}: the heat is not in the page")
    for r in rows("extract", "triple-points.csv"):
        if not re.search(re.escape(r["kelvin"]) + r"\s+K N/A " + r["first_author"], text):
            fault(f"{r['first_author']} {r['year']}: the triple point is not in the page")


if len(sys.argv) != 2:
    sys.exit(__doc__)
if sys.argv[1] != "--check":
    look(sys.argv[1])
check()
print("faults:", len(faults))
sys.exit(bool(faults))
