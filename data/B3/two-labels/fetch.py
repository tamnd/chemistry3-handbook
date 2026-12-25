#!/usr/bin/env python3
"""Two labels on a phage: the shares that Hershey and Chase freed (1952) with the half-lives of the labels, and six invented counts.

usage:
  python3 -I fetch.py --check   check the numbers, without the network
  python3 -I fetch.py --write   write the invented counts again from the numbers of the paper

The two shares and the two half-lives were typed from the abstract and from two pages of an encyclopaedia. There is nothing to download.
"""

import csv
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL, SEED = 40000, 1952                    # counts in a minute on day 0, and the seed of the scatter
DAYS = {"all": 0, "water": 28, "cells": 42}  # when each glass is counted
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def labels(folder):
    with open(os.path.join(HERE, folder, "labels.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def left(days, half):
    """The share of a label that is still there after so many days."""
    return 0.5 ** (days / half)


def invented():
    """Six counts as a notebook could have them: the shares of the paper, the decay, and the scatter of a count."""
    luck, rows = random.Random(SEED), []
    for r in labels("extract"):
        half, freed = float(r["half_life_days"]), float(r["freed_percent"]) / 100
        for glass, day in DAYS.items():
            true = TOTAL * {"all": 1, "water": freed, "cells": 1 - freed}[glass] * left(day, half)
            rows.append([r["label"], glass, str(day), str(round(luck.gauss(true, true ** 0.5), -1)).split(".")[0]])
    return rows


def check():
    if labels("extract") != labels("typed-again"):
        fault("the two typings differ")
    with open(os.path.join(HERE, "extract", "counts.csv"), newline="", encoding="utf-8") as f:
        rows = [[r["label"], r["glass"], r["day"], r["counts_per_minute"]] for r in csv.DictReader(f)]
    if rows != invented():
        fault("the counts are not the ones that the program draws")
    half = {r["label"]: float(r["half_life_days"]) for r in labels("extract")}
    freed = {r["label"]: float(r["freed_percent"]) for r in labels("extract")}
    for name in half:
        back = {g: float(n) / left(float(d), half[name]) for s, g, d, n in rows if s == name}
        found = 100 * back["water"] / back["all"]
        print(f"{name}: on day 0 {back['all']:.0f} in all, {back['water']:.0f} in the water, {back['cells']:.0f} in the cells; {found:.1f} percent are free")
        if abs(found - freed[name]) > 1 or abs(back["water"] + back["cells"] - back["all"]) > 0.02 * back["all"]:
            fault(f"the corrected counts of {name} do not give the shares of the paper")


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        with open(os.path.join(HERE, "extract", "counts.csv"), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([["label", "glass", "day", "counts_per_minute"], *invented()])
    elif sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
