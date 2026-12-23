#!/usr/bin/env python3
"""The pH of eight foods from a list of the food agency of the United States (2007): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the list to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"pH-FDA.pdf": "https://www.healthycanning.com/wp-content/uploads/pH-FDAapproximatepHoffoodslacf-phs.pdf"}
FIRST = {"ethanoic acid": 4.757, "citric acid": 3.128, "malic acid": 3.459, "tartaric acid": 3.036, "phosphoric acid": 2.148}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "ph.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    if len(rows) != 8:
        fault("the table has not eight foods")
    groups = {"whole": [], "one charge": [], "border inside": []}
    for r in rows:
        low, high, border = float(r["lowest_ph"]), float(r["highest_ph"]), FIRST[r["acid"]]
        if not 1 < low <= high < 7:
            fault(f"{r['food']}: the range is not a range of a sour food")
        group = "whole" if high < border else "one charge" if low > border else "border inside"
        groups[group].append(r["food"])
    for name, foods in groups.items():
        print(f"{name}: {', '.join(foods)}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
