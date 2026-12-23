#!/usr/bin/env python3
"""Oxygen in fresh water (Table 6.2-2 of the US Geological Survey): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the report to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"tm9a6.2.pdf": "https://pubs.usgs.gov/tm/09/a6.2/tm9a6.2.pdf"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "oxygen.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    if table("extract") != table("typed-again"):
        fault("the two typings are not the same")
    rows = [tuple(float(x) for x in r.values()) for r in table("extract")]
    if len(rows) != 10 or rows[0][0] != 0 or rows[-1][0] != 40:
        fault("not ten rows from 0 to 40 °C")
    for (t0, a0, b0), (t1, a1, b1) in zip(rows, rows[1:]):
        if not (t0 < t1 and a0 > a1 and b0 > b1):
            fault(f"the oxygen does not fall between {t0:g} and {t1:g} °C")
    for t, low, high in rows:
        # Henry's law for the oxygen in moist air: the vapour takes 4.6 mmHg at 0 °C and 55 mmHg at 40 °C from both pressures
        if not (700 - 60) / (760 - 60) - 0.001 < low / high < (700 - 4) / (760 - 4) + 0.001:
            fault(f"{t:g} °C: the ratio of the two pressures is wrong")
        print(f"{t:g} °C: {high} mg/L at 760 mmHg, ratio of the two pressures {low / high:.4f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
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
