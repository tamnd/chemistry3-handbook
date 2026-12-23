#!/usr/bin/env python3
"""Three tables of Bower and Bates (1955), buffer solutions of Clark and Lubs: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "jresv55n4p197_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/55/" + NAME
FORM = {"3": (19, 4.1, 5.9), "4": (23, 5.8, 8.0), "5": (23, 8.0, 10.2)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "buffers.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    for name, (count, first, last) in FORM.items():
        part = [(float(r["pH"]), float(r["x_mL"])) for r in rows if r["table"] == name]
        if len(part) != count or part[0][0] != first or part[-1][0] != last:
            fault(f"table {name}: the number of rows or the ends are wrong")
        for (p, x), (q, y) in zip(part, part[1:]):
            if round(q - p, 3) != 0.1 or not 0 < y - x < 4:
                fault(f"table {name}: the step from pH {p} to {q} is wrong")
    points = [(float(r["x_mL"]), float(r["x_mL"]) * 10 ** -float(r["pH"])) for r in rows if r["table"] == "3"][-8:]
    mx, my = (sum(p[k] for p in points) / 8 for k in (0, 1))
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    end = mx - my / slope
    print(f"the last eight points of the phthalate meet the axis at {end:.1f} mL, and the slope gives the constant {-math.log10(-slope):.2f}")
    if abs(end - 50.2) > 0.1:
        fault("the end of the phthalate is not at 50.2 mL")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-23; compare the numbers by eye")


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
