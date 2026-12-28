#!/usr/bin/env python3
"""The carbon-13 lines of the 2-norbornyl cation at two temperatures for Chapter 14 of volume O3.

usage: python fetch.py --check   compare the two readings, and test that the mean of the cold lines is the warm line, without the network

The numbers were read from a printed figure, once by eye and once by a program that measures the picture. The figure is not kept here.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    first, second = rows("extract", "lines.csv"), rows("extract", "lines-second-reading.csv")
    for a, b in zip(first, second):
        if (a["temperature_celsius"], a["carbon_atoms"]) != (b["temperature_celsius"], b["carbon_atoms"]):
            fault("the two readings do not name the same lines")
        if abs(float(a["shift_ppm"]) - float(b["shift_ppm"])) > 3:
            fault(f"{a['carbon_atoms']}: the two readings are more than 3 ppm apart")
    x = {(r["temperature_celsius"], r["carbon_atoms"]): float(r["shift_ppm"]) for r in first}
    three = (2 * x["-159", "1 2"] + x["-159", "5 and 6"]) / 3
    other = (2 * x["-159", "3 7 and 4"] + x["-159", "5 and 6"]) / 3
    print(f"C1, C2 and C6: the mean of the cold lines is {three:.0f} ppm, the warm line stands at {x['-80', '1 2 6']:.0f} ppm")
    print(f"C3, C5 and C7: the mean of the cold lines is {other:.0f} ppm, the warm line stands at {x['-80', '3 5 7']:.0f} ppm")
    if abs(three - x["-80", "1 2 6"]) > 4 or abs(other - x["-80", "3 5 7"]) > 4:
        fault("a warm line is not the mean of the cold ones")


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
