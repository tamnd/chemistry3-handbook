#!/usr/bin/env python3
"""The computed hum of ethanol: check the two short records, or write the whole record.

usage:
  python fetch.py --check     compute the readings of extract/ again and compare them, without the network
  python fetch.py FOLDER      write the whole record of 16,384 readings to FOLDER/hum.csv as well

Nothing is fetched. The signal comes from the formula in hum().
"""

import cmath
import csv
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPLITTING, TAU = 7.1, 0.5
CH2, CH3 = -422.1, -1410.5
LINES = [(CH2 + d * SPLITTING, a) for d, a in ((-1.5, 0.25), (-0.5, 0.75), (0.5, 0.75), (1.5, 0.25))]
LINES += [(CH3 + d * SPLITTING, a) for d, a in ((-1, 0.75), (0, 1.5), (1, 0.75))]
FILES = {"eight-readings.csv": (8, 885), "second-record.csv": (32, 600)}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def hum(t):
    """The signal at the time t in s: seven arrows that turn and fade."""
    return sum(a * cmath.exp((2j * math.pi * f - 1 / TAU) * t) for f, a in LINES)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [(int(r["n"]), int(r["t_us"]), float(r["length"]), float(r["angle_deg"])) for r in csv.DictReader(f)]


def mean(rows, nu):
    return sum(cmath.rect(r, math.radians(a)) * cmath.exp(-2j * math.pi * nu * t * 1e-6) for _, t, r, a in rows) / len(rows)


def check():
    for name, (count, step) in FILES.items():
        rows = table(name)
        want = [(n, n * step, round(abs(hum(n * step * 1e-6)), 2), float(round(math.degrees(cmath.phase(hum(n * step * 1e-6))))))
                for n in range(count)]
        if rows != want:
            fault(f"{name} does not agree with the formula")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for h, name in (row.split() for row in f):
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != h:
                    fault(f"{name} has another checksum")
    sizes = [round(abs(mean(table("eight-readings.csv"), k / (8 * 885e-6))), 2) for k in range(-4, 4)]
    if sizes != [0.04, 2.01, 2.94, 0.06, 0.04, 0.03, 0.03, 0.04]:
        fault(f"the means of the eight readings are {sizes}")
    second = table("second-record.csv")
    tops = [max(range(a, b), key=lambda nu: abs(mean(second, nu))) for a, b in ((-600, -200), (100, 400))]
    if tops != [-423, 257]:
        fault(f"the tops of the second record are at {tops} Hz")
    print(f"means of the eight readings: {sizes}; tops of the second record at {tops[0]} and {tops[1]} Hz")


def write(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "hum.csv"), "w", newline="", encoding="utf-8") as f:
        rows = csv.writer(f, lineterminator="\n")
        rows.writerow(["n", "t_us", "first_shadow", "second_shadow"])
        for n in range(16384):
            s = hum(n * 208e-6)
            rows.writerow([n, n * 208, f"{s.real:.5f}", f"{s.imag:.5f}"])


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        write(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
