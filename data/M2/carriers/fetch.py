#!/usr/bin/env python3
"""Conductivity of a crystal of germanium between 30 and 170 °C, from a figure in a thesis of the Universitat de Barcelona.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the thesis into FOLDER, and check it and the numbers
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://diposit.ub.edu/bitstreams/d8718e62-9ff4-41d8-8927-d806def983f7/download"
BOLTZMANN = 8.617333e-5                                  # eV for each kelvin
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [(int(r["celsius"]), float(r["kappa_S_per_m"])) for r in csv.DictReader(f)]


def gap(rows):
    """Twice the slope of ln(conductivity) against 1/T, in electronvolts."""
    x = [1 / (t + 273.15) for t, _ in rows]
    y = [math.log(k) for _, k in rows]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return -2 * BOLTZMANN * slope


def check():
    one, two = table("carriers.csv"), table("carriers-second-reading.csv")
    if [t for t, _ in one] != list(range(30, 171, 10)) or [t for t, _ in two] != [t for t, _ in one]:
        fault("the temperatures are not 30, 40, ... 170 °C")
    far = max(abs(a / b - 1) for (_, a), (_, b) in zip(one, two))
    if far > 0.015:
        fault(f"the two readings differ by {100 * far:.1f} percent")
    if any(b <= a for (_, a), (_, b) in zip(one, one[1:])):
        fault("the conductivity does not grow at each step")
    for rows in (one, two):
        if not 0.655 < gap(rows) < 0.675:
            fault(f"the gap is {gap(rows):.3f} eV, and the thesis has 0.671 eV for this figure")
    print(f"{len(one)} points; the readings differ by {100 * far:.1f} percent at most; gaps {gap(one):.3f} and {gap(two):.3f} eV")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, "thesis.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["thesis.pdf"]:
            fault("thesis.pdf is not the file that was read for this data set; compare the figure by eye")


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
