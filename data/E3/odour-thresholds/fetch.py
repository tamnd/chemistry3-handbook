#!/usr/bin/env python3
"""Smells and their thresholds: get the coffee paper, look for the numbers of the table in it, and check the tables.

usage:
  python3 -I fetch.py DIR       download the paper to DIR, compare the numbers with it, then check the tables
  python3 -I fetch.py --check   check the tables only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://www.mdpi.com/2304-8158/14/18/3192"
R, T = 8.314462618, 298.15
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def words(folder):
    request = urllib.request.Request(PAPER, headers={"User-Agent": "handbook-check/1.0"})
    with urllib.request.urlopen(request, timeout=90) as page:
        text = page.read().decode("utf-8")
    text = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", text)))
    seen = []
    for row in table("coffee"):
        w = f"{row['amount']}±{row['sd']}"
        if w not in text:
            faults.append(f"coffee: {w} is not in the text")
        else:
            seen.append(text.index(w))
    # The page around the paper changes from day to day, so only the part with the numbers is kept, and its checksum is steady.
    with open(os.path.join(folder, "coffee.txt"), "w", encoding="utf-8") as f:
        f.write(text[min(seen, default=0) : max(seen, default=0) + 40])


def check():
    for name, rows in (("coffee", 19), ("peanut-oil", 8), ("tea-ranges", 3), ("air-water", 8), ("vapour-pressure", 13)):
        if len(table(name)) != rows:
            faults.append(f"{name} has not its {rows} rows")
    for r in table("coffee"):
        print(f"{r['name']}: {float(r['amount']) / float(r['threshold']):.3g} times its threshold")
    for r in table("tea-ranges"):
        print(f"{r['name']}: the thresholds differ by a factor of {float(r['highest']) / float(r['lowest']):.2g}")
    for r in table("air-water"):
        print(f"{r['name']}: air over water {1 / (float(r['hcp_mol_per_m3_Pa']) * R * T):.2g}")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] != "--check":
        words(sys.argv[1])
    check()
    for f in faults:
        print("FAULT", f)
    print("the tables are good" if not faults else "the tables are not good")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
