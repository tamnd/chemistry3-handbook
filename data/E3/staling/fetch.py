#!/usr/bin/env python3
"""Firming and drying of two breads in four places (Alpers and others 2021): check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network

There is nothing to download. The numbers of extract/storage.csv were typed on 2026-12-27 from Tables 2, 3 and 4 of the paper,
read in the full text of Europe PMC (PMC7824337). The check looks at the order of the rows and at the ratio of the firming rate
to the normalised rate. The paper divides all rates of one bread by one number, so this ratio must be the same in its four rows.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def check():
    faults = 0
    with open(os.path.join(HERE, "extract", "storage.csv"), newline="", encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    if [r["bread"] for r in table] != ["wheat"] * 4 + ["sourdough"] * 4:
        faults += 1
        print("fault: want four rows of wheat and four of sourdough")
    for bread in ("wheat", "sourdough"):
        rows = [r for r in table if r["bread"] == bread]
        ratios = [float(r["firming_N_per_day"]) / float(r["normalised_N_per_day"]) for r in rows]
        if max(ratios) / min(ratios) > 1.06:
            faults += 1
            print(f"fault: the ratios of {bread} are {ratios}")
        by = {(r["place"], r["wrapping"]): r for r in rows}
        room, fridge = by["room", "plastic bag"], by["fridge", "plastic bag"]
        a, b = (float(r["firming_N_per_day"]) for r in (room, fridge))
        gap = math.hypot(float(room["firming_sd"]), float(fridge["firming_sd"]))
        print(f"{bread:10} fridge over room {b / a:.2f}, difference {b - a:.2f} N per day, {(b - a) / gap:.1f} times the joint standard deviation")
    return faults


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if check() else 0)
