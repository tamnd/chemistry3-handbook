#!/usr/bin/env python3
"""The red layer of a steak: get the paper, look for the numbers of the table in it, and check the table.

usage:
  python3 -I fetch.py DIR       download the paper to DIR, compare the numbers with it, then check the table
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12249019/fullTextXML"
faults = []


def table():
    with open(os.path.join(HERE, "extract", "depth.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def words(folder):
    request = urllib.request.Request(PAPER, headers={"User-Agent": "Mozilla/5.0 (compatible; reader/1.0)"})
    with urllib.request.urlopen(request, timeout=120) as page:
        text = page.read().decode("utf-8")
    text = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", text)))
    with open(os.path.join(folder, "paper.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    for row in table():
        for key in ("depth_mm",):
            if row[key] and row[key] not in text:
                faults.append(f"{row[key]} is not in the text")


def check():
    rows = table()
    if len(rows) != 20:
        faults.append("the table has not its twenty rows")
    d = {(r["animal"], r["pack"], r["day"]): float(r["depth_mm"]) for r in rows if r["depth_mm"]}
    for a in ("young", "mature"):
        print(f"{a}, day 4: the red layer is {d[a, 'gas', '4'] / d[a, 'film', '4']:.2f} times as deep in 80 percent of oxygen as under film")
        if not 1.2 < d[a, "gas", "4"] / d[a, "film", "4"] < 1.7:
            faults.append(f"{a}: the ratio is not the one of the chapter")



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
