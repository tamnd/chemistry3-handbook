#!/usr/bin/env python3
"""Compute the raw signal of hydrogen chloride of P5, Chapter 12, and the spectra that come out of it.

usage:
  python3 -I fetch.py --check    compute the tables again from extract/lines.csv and compare them with extract/
  python3 -I fetch.py --write    write the tables again

Nothing is fetched, and only the standard library is used. The lamp and the lines are those of figs/P5/_p5_12.py. A computer may round
the last digit differently, so the check lets each number differ by one unit of its last place.
"""

import cmath
import csv
import math
import os
import random
import sys

EXTRACT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
LASER = 15798.0                 # readings in a centimetre: one for each wave of the red light
FINE, ALL = 2 ** 20, 65536      # points of the whole signal on both sides, and the readings that we keep
WIDTH, REACH = 0.15, 60         # 1/cm: the full width of a line at half height, and how far its feet are followed
HEAT = 1.380649e-23 * 1300.0 / (6.62607015e-34 * 2.99792458e10)     # the heat of the lamp at 1300 K, 1/cm
ONE, SCANS = 20.0, 16           # the noise of one scan for each reading, in millionths of the spike
WAYS = (8192, 16384, 32768, 65536)


def lamp(nu):
    """The light of the empty machine: a glowing rod of 1300 K, and two ends that we drew."""
    if nu <= 0:
        return 0.0
    return nu ** 3 / math.expm1(nu / HEAT) / (1 + math.exp(-(nu - 620) / 45)) / (1 + math.exp((nu - 4300) / 260))


def lights():
    """The light at each point of the fine scale, with the gas and without it."""
    dx, n = LASER / FINE, FINE // 2 + 1
    dark = [0.0] * n
    with open(os.path.join(EXTRACT, "lines.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            place, height = float(row["wavenumber"]), float(row["absorbance"])
            for i in range(max(0, int((place - REACH) / dx)), min(n, int((place + REACH) / dx))):
                dark[i] += height / (1 + (2 * (i * dx - place) / WIDTH) ** 2)
    empty = [lamp(i * dx) for i in range(n)]
    return [s * 10 ** -a if a else s for s, a in zip(empty, dark)], empty


def waves(x):
    """The sum of x[j] exp(2 pi i j k / n) for each k below n, by halves. The length n is a power of two."""
    n = len(x)
    if n == 1:
        return x
    a, b = waves(x[0::2]), waves(x[1::2])
    turn = 2j * math.pi / n
    b = [cmath.exp(turn * k) * v for k, v in enumerate(b)]
    return [p + q for p, q in zip(a, b)] + [p - q for p, q in zip(a, b)]


def signals():
    """The two signals at the first ALL readings in millionths of the spike of the empty machine. One goes into the real part of
    the numbers and the other one into the imaginary part, so that one computation does both."""
    gas, empty = lights()
    half = FINE // 2
    both = [complex(g, e) for g, e in zip(gas, empty)]
    both += [both[FINE - j] for j in range(half + 1, FINE)]
    spike = sum(v.imag for v in both)
    parts = FINE // ALL
    out = [0j] * ALL
    for r in range(parts):
        turn = 2j * math.pi * r / FINE
        out = [s + cmath.exp(turn * k) * v for k, (s, v) in enumerate(zip(out, waves(both[r::parts])))]
    return [1e6 * v.real / spike for v in out], [1e6 * v.imag / spike for v in out]


def brightness(nu, raw, n):
    """The way back at one wavenumber, as the lab does it: each reading times its weight times the trial wave."""
    turn, fade = 2 * math.pi * nu / LASER, math.pi / n
    return raw[0] / 2 + sum(raw[k] * (0.5 + 0.5 * math.cos(fade * k)) * math.cos(turn * k) for k in range(1, n))


def absorbance(nu, gas, empty, n):
    return -math.log10(brightness(nu, gas, n) / brightness(nu, empty, n))


def tables():
    dice = random.Random(1225)
    clean = signals()
    one, total = None, [[0.0] * ALL, [0.0] * ALL]
    for _ in range(SCANS):          # sixteen scans of each, one after another, and their mean
        scan = [[v + dice.gauss(0, ONE) for v in s] for s in clean]
        one = one or scan
        total = [[t + v for t, v in zip(a, b)] for a, b in zip(total, scan)]
    gas, empty = ([round(v / SCANS) for v in t] for t in total)
    raw = [["point", "gas", "empty"], *([k, g, e] for k, (g, e) in enumerate(zip(gas, empty)))]
    spectra = [["wavenumber", "eighth", "quarter", "half", "all"]]
    for i in range(22):
        nu = 2922.8 + 0.2 * i
        spectra.append([f"{nu:.1f}", *(round(1000 * absorbance(nu, gas, empty, n)) for n in WAYS)])
    quiet = [["wavenumber", "one", "sixteen"]]
    for nu in range(2400, 2500):
        quiet.append([nu, round(1e5 * absorbance(nu, *one, WAYS[2])), round(1e5 * absorbance(nu, gas, empty, WAYS[2]))])
    return {"raw.csv": raw, "spectra.csv": spectra, "quiet.csv": quiet}


def same(name, rows):
    """Whether a table of extract/ is the computed one, up to one unit in the last place."""
    with open(os.path.join(EXTRACT, name), newline="", encoding="utf-8") as f:
        old = list(csv.reader(f))
    if len(old) != len(rows) or old[0] != rows[0]:
        return False
    return all(float(a[0]) == float(b[0]) and all(abs(int(x) - y) <= 1 for x, y in zip(a[1:], b[1:])) for a, b in zip(old[1:], rows[1:]))


def main(args):
    if args not in (["--check"], ["--write"]):
        print(__doc__)
        return 2
    for name, rows in tables().items():
        if args == ["--write"]:
            with open(os.path.join(EXTRACT, name), "w", newline="", encoding="utf-8") as f:
                csv.writer(f, lineterminator="\n").writerows(rows)
        elif not same(name, rows):
            print(f"fault: extract/{name} is not what the program computes")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
