#!/usr/bin/env python3
"""Eight gains of weight from Rey, Boyle and Lavoisier, and the full gains from the formulas.

The three books are scans. Their pages were read by eye, so there is nothing to get from the network.

usage:
  python fetch.py --check     compute the full gains again and check the two tables
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEIGHT = {"H": 1.008, "C": 12.011, "O": 15.999, "Ca": 40.078, "Zn": 65.38, "Sn": 118.71, "Pb": 207.2}
START = {"SnO2": {"Sn": 1}, "PbO": {"Pb": 1}, "Pb3O4": {"Pb": 3}, "ZnO": {"Zn": 1}, "Ca(OH)2": {"Ca": 1, "O": 1}, "CaCO3": {"Ca": 1, "O": 1}}
HEAD = ["row", "year", "who", "what", "vessel", "before", "before_unit", "change", "change_unit", "source", "page", "remark"]


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def atoms(formula):
    formula = re.sub(r"\((\w+)\)(\d)", lambda m: m.group(1) * int(m.group(2)), formula)
    count = {}
    for name, number in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        count[name] = count.get(name, 0) + int(number or 1)
    return count


def mass(count):
    return sum(WEIGHT[name] * number for name, number in count.items())


def main():
    faults = []
    for r in rows("full-gains"):
        gain = 100 * (mass(atoms(r["formula"])) / mass(START[r["formula"]]) - 1)
        if f"{gain:.1f}" != r["gain_percent"]:
            faults.append(f"{r['formula']}: the table has {r['gain_percent']}, the formula gives {gain:.2f}")
    gains = rows("gains")
    if "".join(r["row"] for r in gains) != "ABCDEFGH":
        faults.append("the rows are not A to H")
    for r in gains:
        if list(r) != HEAD or not all(r.values()):
            faults.append(f"row {r['row']}: an empty cell or a wrong head")
        if r["before_unit"].rstrip("s") != r["change_unit"].rstrip("s"):
            faults.append(f"row {r['row']}: two different units")
        change = [float(x) for x in r["change"].split(" to ")]
        print(r["row"], r["what"], " to ".join(f"{100 * x / float(r['before']):.2f}" for x in change), "percent")
    for text in faults:
        print("fault: " + text)
    return 1 if faults else 0


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(main())
