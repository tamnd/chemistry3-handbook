#!/usr/bin/env python3
"""INVENTED pairs of clicks for P10, Chapter 13: a flat ring of forty detectors, two sources, and a few pairs that belong to nothing.

usage:
  python3 -I fetch.py --write   write the files of extract/
  python3 -I fetch.py --check   compare the files with what the program makes

A fixed seed and the standard library only, so the files are the same each time.
"""

import math
import os
import random
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
FIRST = "# INVENTED, made by fetch.py with a fixed seed. Nobody measured it.\n"
N, R = 40, 40.0                                  # forty detectors, a ring with a radius of 40 mm on the sheet
SOURCES = {"P": (14.0, 10.0), "Q": (-18.0, -8.0)}         # mm to the right of the middle and upward
PLAN = {"P": 15, "Q": 10, "chance": 5}
WALK = 0.8                                       # mm, the scatter of the meeting place


def seat(x, y):
    """The number of the detector at (x, y). Number 40 is at the top, and the numbers go round like those of a clock."""
    k = round(math.degrees(math.atan2(x, y)) / (360 / N)) % N
    return k or N


def ends(x, y, a):
    """Where a line through (x, y) with the direction a meets the ring."""
    u, v = math.cos(a), math.sin(a)
    b = x * u + y * v
    root = math.sqrt(b * b - x * x - y * y + R * R)
    return [seat(x + s * u, y + s * v) for s in (-b + root, -b - root)]


def pairs():
    r = random.Random(1013)
    out = []
    for name, n in PLAN.items():
        while sum(1 for p in out if p[2] == name) < n:
            if name == "chance":                 # one photon from each of two decays, the others were lost
                one, two = (ends(*SOURCES[s], r.uniform(0, 2 * math.pi))[0] for s in r.choices("PQ", (15, 10), k=2))
                if min((one - two) % N, (two - one) % N) < 8:
                    continue                     # the machine takes only detectors on opposite sides
            else:
                x, y = SOURCES[name]
                one, two = ends(x + r.gauss(0, WALK), y + r.gauss(0, WALK), r.uniform(0, math.pi))
            out.append((min(one, two), max(one, two), name))
    r.shuffle(out)
    return out


def files():
    p = pairs()
    out = {"pairs.csv": FIRST + "pair,first_detector,second_detector\n" + "".join(f"{i},{a},{b}\n" for i, (a, b, _) in enumerate(p, 1))}
    out["answer.csv"] = FIRST + "# P and Q are the two sources, at (14, 10) and (-18, -8) mm from the middle of a ring of 40 mm\npair,origin\n" + "".join(
        f"{i},{s}\n" for i, (_, _, s) in enumerate(p, 1))
    return out


def main(args):
    if args == ["--write"]:
        os.makedirs(OUT, exist_ok=True)
        for name, text in files().items():
            with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
                f.write(text)
        return 0
    if args == ["--check"]:
        bad = 0
        for name, text in files().items():
            with open(os.path.join(OUT, name), encoding="utf-8") as f:
                if f.read() != text:
                    print("fault:", name, "is not what the program makes")
                    bad = 1
        print("good" if not bad else "not good")
        return bad
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
