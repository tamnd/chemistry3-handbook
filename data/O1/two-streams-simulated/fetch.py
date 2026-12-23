#!/usr/bin/env python3
"""Make the simulated data set two-streams-simulated and check its numbers.

Nobody measured these six rates. This program makes them from two constants of the data set rates-1940 and a scatter, so the program is the source of the set. It uses the random numbers of Python (random.Random, https://docs.python.org/3/library/random.html) with a fixed seed.

usage:
  python3 -I fetch.py           print the rates
  python3 -I fetch.py --write   write extract/rates.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers, without the network
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "rates.csv")

SEED = 1
K, K2 = 0.237, 4.75            # 2-bromopropane at 55 °C, 1e-5 1/s and 1e-5 L/(mol s), from the set rates-1940
BASE = (0.0, 0.01, 0.05, 0.1, 0.5, 1.0)                    # mol/L
SCATTER = 0.03                 # the standard deviation of one rate, as a part of it
HEAD = "base_mol_per_l,rate_1e-5_per_s"


def rates(seed=SEED):
    rng = random.Random(seed)
    return [(b, (K + K2 * b) * (1 + rng.gauss(0, SCATTER))) for b in BASE]


def text(rows):
    lines = ["# SIMULATED rate constants of 2-bromopropane with base, made by fetch.py. Nobody measured them.", HEAD]
    return "\n".join(lines + [f"{b:g},{k:.3g}" for b, k in rows]) + "\n"


def line(rows):
    """Slope and start of the best straight line, each point with a weight that goes with its own size."""
    w = [1 / k ** 2 for _, k in rows]
    s, x, y = sum(w), sum(a * b for a, (b, _) in zip(w, rows, strict=True)), sum(a * k for a, (_, k) in zip(w, rows, strict=True))
    xx, xy = sum(a * b * b for a, (b, _) in zip(w, rows, strict=True)), sum(a * b * k for a, (b, k) in zip(w, rows, strict=True))
    slope = (s * xy - x * y) / (s * xx - x * x)
    return slope, (y - slope * x) / s


def main(argv):
    rows = rates()
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text(rows))
        return 0
    if argv != ["--check"]:
        print(text(rows), end="")
        return 0
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text(rows):
            print("fault: extract/rates.csv is not what the program makes")
            return 1
    slope, start = line(rows)
    if abs(slope / K2 - 1) > 0.06 or abs(start / K - 1) > 0.06:
        print("fault: the line does not give the two constants back")
        return 1
    print(f"{len(rows)} rates; the best line has the slope {slope:.2f} and starts at {start:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
