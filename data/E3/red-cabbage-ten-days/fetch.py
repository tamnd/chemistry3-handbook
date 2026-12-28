#!/usr/bin/env python3
"""Red cabbage for ten days: get the paper, look for the numbers of the table in it, and check the table.

usage:
  python3 -I fetch.py DIR       download the paper to DIR, compare the numbers with it, then check the table
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13609543/fullTextXML"
faults = []


def table():
    with open(os.path.join(HERE, "extract", "amounts.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def words(folder):
    request = urllib.request.Request(PAPER, headers={"User-Agent": "Mozilla/5.0 (compatible; reader/1.0)"})
    with urllib.request.urlopen(request, timeout=120) as page:
        text = page.read().decode("utf-8")
    text = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", text)))
    with open(os.path.join(folder, "paper.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    for row in table():
        for key in ("day_1", "day_5", "day_10", "k_per_day", "half_life_d"):
            if row[key] and row[key] not in text:
                faults.append(f"{row[key]} is not in the text")


def check():
    rows = table()
    if len(rows) != 7:
        faults.append("the table has not its seven rows")
    for r in rows:
        k = math.log(float(r["day_1"]) / float(r["day_10"])) / 9
        print(f"{r['sample']}: k from days 1 and 10 is {k:.4f} per day, half-life {math.log(2) / k:.1f} days; the paper has {r['k_per_day']} and {r['half_life_d']}")
        if abs(k - float(r["k_per_day"])) > 0.0008:
            faults.append(f"{r['sample']}: the rate constant does not follow from days 1 and 10")



def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        os.makedirs(sys.argv[1], exist_ok=True)
        words(sys.argv[1])
    check()
    for f in faults:
        print("fault:", f)
    print("no fault" if not faults else f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
