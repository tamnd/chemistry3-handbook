#!/usr/bin/env python3
"""How fast C becomes U in hot water: four rate constants of a paper of 2016, and what a reader computes from them.

usage:
  python3 -I fetch.py --check   check the numbers and the answers of the page, without the network

The four numbers and the enthalpy of activation were typed from the paper. There is nothing to download.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R, DH = 8.314462618, 23.4 * 4184             # J/(mol K), and the enthalpy of activation of the paper in J/mol
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rates(folder):
    with open(os.path.join(HERE, folder, "rates.csv"), newline="", encoding="utf-8") as f:
        return {(r["what"], int(r["temperature_C"])): float(r["rate_per_second"]) for r in csv.DictReader(f)}


def near(name, value, want, part=0.02):
    print(f"{name}: {value:.4g}")
    if abs(value / want - 1) > part:
        fault(f"{name} is not {want}")


def eyring(warm, cold):
    """How many times slower at `cold` than at `warm`, both in degrees Celsius."""
    a, b = warm + 273.15, cold + 273.15
    return a / b * math.exp(DH / R * (1 / b - 1 / a))


def check():
    if rates("extract") != rates("typed-again"):
        fault("the two typings differ")
    k, free = rates("extract"), "free C in water"
    hot, warm = k[free, 130], k[free, 90]
    near("half-life at 130 C in hours", math.log(2) / hot / 3600, 29.6)
    near("half-life at 90 C in days", math.log(2) / warm / 86400, 36.5)
    slope = R * math.log(hot / warm) / (1 / 363.15 - 1 / 403.15)
    near("activation energy in kJ/mol", slope / 1000, 103)
    cold = warm * math.exp(-slope / R * (1 / 298.15 - 1 / 363.15))
    near("rate constant at 25 C", cold, 1.3e-10)
    near("half-life at 25 C in years", math.log(2) / cold / 3.156e7, 170)
    near("the same from the number of the paper", math.log(2) / k[free, 25] / 3.156e7, 137)
    near("protection in a single strand", warm / k["C in a single strand", 90], 2.27)
    near("slower at 4 C than at 37 C", eyring(37, 4), 103)
    near("slower at -20 C than at 37 C", eyring(37, -20), 6320)


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
