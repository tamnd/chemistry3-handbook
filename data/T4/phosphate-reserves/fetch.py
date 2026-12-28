#!/usr/bin/env python3
"""The reserves of phosphate rock in four yearly sheets of the U.S. Geological Survey, and the numbers of lab:ore-reserves-that-grow.

usage:
  python3 -I fetch.py DIR       get the sheets of 2020, 2022 and 2025 into DIR and compare their sums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The world numbers of the sheet of 2000 are those of the data set data/I1/group-15, which read that sheet.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://pubs.usgs.gov/periodicals/mcs{0}/mcs{0}-phosphate.pdf"
SUMS = {2020: "0b229f098fb71953675ebc0c641659c82a09876f3d2edaacffec9706f8b91aab", 2022: "dbdaa12196135c795e97595e26d9d7ce7bd4dc2a39b33a389b8e0ab24839ab33",
        2025: "1680ad2ff3c481b5413a9ae686eed9c6a7ac72662373370ffa7f8ce311c36631"}
faults = []


def rows(place):
    with open(os.path.join(HERE, "extract", "sheets.csv"), encoding="utf-8") as f:
        return [r for r in csv.DictReader(line for line in f if not line.startswith("#")) if r["place"] == place]


def look(folder):
    """Get the three sheets and compare each one with the sum of the file that was read."""
    os.makedirs(folder, exist_ok=True)
    for year, right in SUMS.items():
        path = os.path.join(folder, f"mcs{year}-phosphate.pdf")
        if not os.path.exists(path):
            ask = urllib.request.Request(PAGE.format(year), headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != right:
                faults.append(f"the sheet of {year} is not the file that was read")


def same(what, got, printed, digits=0):
    if round(got, digits) != printed:
        faults.append(f"{what}: {got:.3f} and not {printed}")


def check():
    world = {int(r["sheet"]): (int(r["production_kt"]), int(r["reserves_kt"])) for r in rows("World")}
    for sheet, years in {2000: 87, 2020: 288, 2022: 323, 2025: 308}.items():
        use, reserve = world[sheet]
        same(f"years of the sheet {sheet}", reserve / use, years)
    # the rock of the sheet of 2000, dug on with a growth of 2.2 percent a year, and what was dug in 25 years with the mean of both ends
    same("growth in a year, percent", 100 * math.log(240 / 138) / 25, 2.2, 1)
    same("dug in 25 years, with a straight line, Mt", 25 * (138 + 240) / 2, 4725)
    same("left of the sheet of 2000, years", (12000 - 4725) / 240, 30)
    nam = [int(r["production_kt"]) for r in rows("Viet Nam")]
    same("dug in Viet Nam in 2019, 2020 and 2021, Mt", sum(nam[1:4]) / 1000, 14.7, 1)
    same("Viet Nam, years", 30000 / 2600, 12)


if len(sys.argv) != 2:
    sys.exit(__doc__)
if sys.argv[1] != "--check":
    look(sys.argv[1])
check()
for line in faults:
    print("fault:", line)
print("faults:", len(faults))
sys.exit(bool(faults))
