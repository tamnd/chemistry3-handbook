#!/usr/bin/env python3
"""Six constants for the refractive index of fused silica, and the index for five colours.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the source file into FOLDER, and compare the constants with it
"""

import csv
import hashlib
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT = "e6d15e364f70de1cad8a96a20f75689f2fba8b21"
URL = f"https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/{COMMIT}/database/data/main/SiO2/nk/Malitson.yml"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: h for h, name in (row.split() for row in f)}


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def constants():
    return [(float(r["B"]), float(r["C_um"])) for r in table("constants.csv")]


def terms(w):
    return [b * w * w / (w * w - c * c) for b, c in constants()]


def check():
    for name, want in sums().items():
        if name.startswith("extract/") and digest(os.path.join(HERE, name)) != want:
            fault(name + " has changed")
    rows = table("five-colours.csv")
    if len(rows) != 5 or len(constants()) != 3:
        fault("five colours and three terms are expected")
    index = {}
    for r in rows:
        one = terms(float(r["lambda_um"]))
        n = index[r["colour"]] = math.sqrt(1 + sum(one))
        now = [f"{x:.4f}" for x in one] + [f"{n:.4f}", f"{100 * ((n - 1) / (n + 1)) ** 2:.2f}"]
        old = [r["term1"], r["term2"], r["term3"], r["n"], r["R_percent"]]
        if now != old:
            fault(f"{r['colour']}: {old} in the table, {now} computed")
    if not index:
        return
    far = index["violet"] - index["red"]
    if f"{far:.4f} {100 * far / index['red']:.1f}" != "0.0103 0.7":
        fault(f"violet minus red is {far:.4f}")
    slope = far / (0.4358 ** -2 - 0.6563 ** -2)
    start = index["red"] - slope * 0.6563 ** -2
    if f"{start:.4f} {slope:.5f} {start + slope * 0.5893 ** -2:.4f}" != "1.4482 0.00351 1.4583":
        fault(f"the straight line is {start:.4f} + {slope:.5f} / lambda squared")
    print(f"5 colours; violet minus red {far:.4f}; line {start:.4f} + {slope:.5f} / lambda squared")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "Malitson.yml")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    if digest(path) != sums()["Malitson.yml"]:
        fault("Malitson.yml is not the file that was read for this data set")
    with open(path, encoding="utf-8") as f:
        numbers = [float(x) for x in re.search(r"coefficients: (.*)", f.read())[1].split()]
    if numbers != [0.0] + [x for pair in constants() for x in pair]:
        fault("the constants are not those of the source file")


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
