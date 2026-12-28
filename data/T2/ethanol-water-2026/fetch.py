#!/usr/bin/env python3
"""Forty-three measured points of the vapour and the liquid of ethanol and water at 101 kPa.

usage:
  python3 -I fetch.py --check  check the extract by itself, without the network
  python3 -I fetch.py FILE     compare the extract with the page that you have saved from
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13491997/
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "extract", "at-101-kpa.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    faults = []
    points = [(float(r["x1"]), float(r["y1"]), float(r["T_K"])) for r in rows]
    if len(rows) != 43 or points != sorted(points):
        faults.append("there are not 43 rows in the order of x1")
    for x, y, t in points:
        if not (0 < x < 1 and 0 < y < 1 and 351.0 < t < 373.2):
            faults.append(f"x1 = {x}: out of the range")
        if (x < 0.88 and y <= x) or (x > 0.91 and y >= x):
            faults.append(f"x1 = {x}: the point lies on the wrong side of the diagonal")
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = re.sub(r"[\s\u00a0\u2009]+", " ", re.sub(r"<[^>]+>", " ", f.read()))
        faults += [f"{r['T_K']} {r['x1']} {r['y1']}: not found in the page" for r in rows if f" {r['T_K']} {r['x1']} {r['y1']} " not in text]
    print("\n".join(faults) or f"{len(rows)} points, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
