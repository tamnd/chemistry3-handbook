#!/usr/bin/env python3
"""Davisson and Germer 1927: get the scan of the paper, and check the typed numbers of Tables I and II.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the scan into FOLDER, and check it and the numbers
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = "https://www.if.ufrj.br/~maximo/Lab-1_arquivos/Davisson-Germer_Diffraction-Electrons-1927.pdf"
NAME = "davisson-germer-1927.pdf"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    deep, surface = table("deep-beams.csv"), table("surface-beams.csv")
    if (len(deep), len(surface)) != (21, 16):
        fault(f"rows: {len(deep)} and {len(surface)}, and the pages have 21 and 16")
    for r in deep:
        want = math.sqrt(150 / float(r["volts"]))              # the rule in the head of their column, in angstrom
        if abs(want / float(r["wave_A"]) - 1) > 0.005:
            fault(f"{r['azimuth']}, {r['volts']} V: the rule gives {want:.3f}, and {r['wave_A']} is printed")
    for r in surface:
        want = math.sqrt(float(r["volts"])) * math.sin(math.radians(float(r["angle_deg"])))
        if abs(want - float(r["rootV_sin"])) > 0.03:
            fault(f"{r['azimuth']}, {r['volts']} V: the product is {want:.2f}, and {r['rootV_sin']} is printed")
    print(f"{len(deep)} beams of Table I, {len(surface)} readings of Table II; {len(faults)} faults")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(SCAN, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file that was read for this data set; compare the tables by eye")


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
