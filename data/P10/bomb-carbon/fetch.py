#!/usr/bin/env python3
"""Carbon-14 in the air of the north, yearly means from 1950 to 2015.

usage:
  python3 -I fetch.py --check  check the table by itself, without the network
  python3 -I fetch.py FILE     compare it with TableS1.csv from the supplement of the paper:
  https://gmd.copernicus.org/articles/10/4405/2017/gmd-10-4405-2017-supplement.zip
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "extract", "north.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))[1:]
    faults = []
    if [float(r[0]) for r in rows] != [1950.5 + k for k in range(66)]:
        faults.append("the table does not have its 66 years")
    if max(rows, key=lambda r: float(r[1])) != ["1964.5", "835.7"]:
        faults.append("the peak is not in 1964")
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], newline="", encoding="utf-8") as f:
            paper = [r[:2] for r in csv.reader(f) if r and re.fullmatch(r"\d{4}\.5", r[0]) and float(r[0]) >= 1950]
        if paper != rows:
            faults.append("the table differs from that of the paper")
    print("\n".join(faults) or f"{len(rows)} years, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
