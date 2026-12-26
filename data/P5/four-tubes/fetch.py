#!/usr/bin/env python3
"""One line in four tubes, seen by a sharp and by a blunt machine: all numbers are computed here, and none is measured.

usage:
  python3 -I fetch.py --check    compute the tables again and compare them with extract/
  python3 -I fetch.py --write    write extract/

Each tube has the same line. Its true absorbance has the area `amount` times 0.006 1/cm. The motion gives a width of 0.0148 1/cm (Gauss),
and the meetings give the width in WIDTH (Lorentz). A machine mixes the light that comes through, and not the absorbance, with a
window of the shape of Gauss.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AMOUNT = {"A": 1, "B": 1, "C": 2, "D": 20}
WIDTH = {"A": 0.013, "B": 0.13, "C": 0.13, "D": 0.013}
MOTION, AREA = 0.0148, 0.006
MACHINES = {"sharp": 0.01, "blunt": 0.25}
STEP, REACH = 0.001, 3.0                       # 1/cm: the fine grid of the computation, and how far the line is followed
N = round(REACH / STEP)


def bell(width):
    """A window of the shape of Gauss with the area 1, as weights on the fine grid from the middle outwards."""
    n = int(3 * width / STEP) + 1
    w = [math.exp(-4 * math.log(2) * (k * STEP / width) ** 2) for k in range(n)]
    total = w[0] + 2 * sum(w[1:])
    return [v / total for v in w]


def smear(y, w):
    """The mean of y around each point with the weights w. Outside the grid the end value goes on."""
    last = len(y) - 1
    return [w[0] * y[i] + sum(v * (y[max(0, i - k)] + y[min(last, i + k)]) for k, v in enumerate(w) if k) for i in range(len(y))]


def true(tube):
    """The true absorbance on the fine grid, from -REACH to REACH."""
    half = WIDTH[tube] / 2
    meet = [half / math.pi / ((k * STEP) ** 2 + half ** 2) for k in range(-N, N + 1)]
    return [AMOUNT[tube] * AREA * v for v in smear(meet, bell(MOTION))]


def seen(tube, machine):
    """The absorbance that the machine writes down."""
    light = smear([10 ** -a for a in true(tube)], bell(MACHINES[machine]))
    return [-math.log10(v) for v in light]


def tables():
    curves = {m: {t: seen(t, m) for t in AMOUNT} for m in MACHINES}
    blunt = [["distance_per_cm", *(t + "_thousandths" for t in AMOUNT)]]
    for k in range(-10, 11):
        blunt.append([f"{k / 10:.1f}"] + [f"{curves['blunt'][t][N + 100 * k] * 1000:.1f}" for t in AMOUNT])
    facts = [["tube", "machine", "height", "area_per_cm", "width_per_cm"]]
    for m in MACHINES:
        for t in AMOUNT:
            y = curves[m][t]
            top = y[N]
            k = next(i for i in range(N + 1) if y[N + i] < top / 2)
            half = (k - 1 + (y[N + k - 1] - top / 2) / (y[N + k - 1] - y[N + k])) * STEP
            facts.append([t, m, f"{top:.4f}", f"{sum(y[N - 1000:N + 1001]) * STEP:.5f}", f"{2 * half:.3f}"])
    return {"blunt.csv": blunt, "heights-and-areas.csv": facts}


def main(args):
    if args not in (["--check"], ["--write"]):
        print(__doc__)
        return 2
    for name, rows in tables().items():
        path = os.path.join(HERE, "extract", name)
        if args == ["--write"]:
            with open(path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f, lineterminator="\n").writerows(rows)
        with open(path, newline="", encoding="utf-8") as f:
            if [list(map(str, r)) for r in rows] != list(csv.reader(f)):
                print("fault:", name, "is not what the program computes")
                return 1
    print("both tables come out again")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
