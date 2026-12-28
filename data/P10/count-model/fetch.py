#!/usr/bin/env python3
"""Counts by chance from our own program: nothing here was measured.

usage:
  python3 -I fetch.py --check    compute all files again and compare them with extract/; no network
  python3 -I fetch.py --write    the same, and write the files of extract/

A count with the mean m is made from its waiting times: the time to the next click is -log(1 - z) for a random number z between 0 and 1, and the clicks
that come before the time m are counted. Python's own generator with a fixed start (seed) gives the same numbers on each computer.

hundred.csv     a hundred minutes with the mean 9.5 (seed 4)
blocks.csv      ten blocks of twenty minutes, nine of them with the mean 9 and one with the mean 12 (seed 4)
soil.csv        a model spectrum of gamma rays from soil, counts in steps of 1 keV (seed 4)
soil-peaks.csv  place and area of seven peaks of soil.csv, each counted in a window less the sides
moss.csv        a model spectrum between 560 and 840 keV for a problem (seed 9)
"""

import csv
import hashlib
import io
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SEED, STEADY, BLOCK, CHANGED, ODD = 4, 9.5, 9, 12, "G"
LETTERS = "ABCDEFGHIJ"
# energy in keV, rays for 100 decays (data/P10/gamma-lines), and the strength of the mother in the model, chosen by us
SOIL = [(238.632, 43.6, 35), (338.32, 11.27, 35), (911.204, 25.8, 35), (968.971, 15.8, 35), (510.77, 22.6, 12.6), (583.187, 85.0, 12.6), (860.557, 12.5, 12.6), (2614.511, 99.75, 12.6),
        (295.224, 18.47, 30), (351.932, 35.72, 30), (609.321, 45.44, 30), (1120.294, 14.9, 30), (1238.1, 5.83, 30), (1764.491, 15.29, 30), (661.657, 85.1, 9), (1460.82, 10.66, 400),
        (510.999, 100, 5)]
MOSS = [(604.721, 97.62, 20), (795.864, 85.46, 20), (661.657, 85.1, 50)]
REST = 510.999


def pois(rng, m):
    """A count with the mean m."""
    if m > 400:
        return max(0, round(rng.gauss(m, math.sqrt(m))))
    n, t = 0, 0.0
    while True:
        t -= math.log(1 - rng.random())
        if t > m:
            return n
        n += 1


def width(e):
    """The spread of a peak in keV; 2.355 times this is its width at half its height, 2.0 keV at 1332 keV."""
    return 0.85 * math.sqrt(0.3 + 0.7 * e / 1332.5)


def edge(e):
    """The largest energy that one hit on an electron can leave in the crystal."""
    return e * 2 * e / (REST + 2 * e)


def expected(lines, scale, slope, e):
    """The mean number of counts between e - 0.5 and e + 0.5 keV."""
    total = slope * math.exp(-e / 420)
    for place, share, strength in lines:
        area = scale * share * strength * (100 / place) ** 0.9
        s = width(place)
        total += area * (math.erf((e + 0.5 - place) / (s * math.sqrt(2))) - math.erf((e - 0.5 - place) / (s * math.sqrt(2)))) / 2
        if e < edge(place):
            total += 1.6 * area * (place / 662) ** 0.4 / edge(place)
    return total


def spectrum(lines, scale, slope, e0, e1, seed):
    rng = random.Random(seed)
    return [(e, pois(rng, expected(lines, scale, slope, e))) for e in range(e0, e1 + 1)]


def peak(rows, middle, half=4, side=8):
    """The counts within half keV of the middle, and those of as many steps in the two sides."""
    d = dict(rows)
    inside = sum(d[middle + k] for k in range(-half, half + 1))
    beside = [d[middle + s * k] for s in (-1, 1) for k in range(half + 1, half + 1 + side)]
    below = sum(beside) * (2 * half + 1) / len(beside)
    return inside, round(below)


def files():
    rng = random.Random(SEED)
    yield "hundred.csv", ("minute", "clicks"), [(k + 1, pois(rng, STEADY)) for k in range(100)]
    rng = random.Random(SEED)
    yield "blocks.csv", ("block", *range(1, 21)), [(b, *[pois(rng, CHANGED if b == ODD else BLOCK) for _ in range(20)]) for b in LETTERS]
    soil = spectrum(SOIL, 4.0, 420, 100, 2700, SEED)
    yield "soil.csv", ("keV", "counts"), soil
    yield "soil-peaks.csv", ("letter", "keV", "inside", "below"), [(a, e, *peak(soil, e)) for a, e in zip("ABCDEFG", (352, 511, 583, 609, 662, 911, 1461), strict=True)]
    yield "moss.csv", ("keV", "counts"), spectrum(MOSS, 0.5, 90, 560, 840, 9)


def text(head, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return out.getvalue()


def main():
    write = sys.argv[1:] == ["--write"]
    if not write and sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    bad = 0
    for name, head, rows in files():
        path, new = os.path.join(HERE, "extract", name), text(head, rows)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
        else:
            with open(path, encoding="utf-8") as f:
                same = f.read() == new
            bad += not same
            print(name, "the same" if same else "DIFFERENT")
    if write:
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
            for name in ["fetch.py", *[f"extract/{n}" for n, _, _ in files()]]:
                with open(os.path.join(HERE, name), "rb") as g:
                    f.write(f"{hashlib.sha256(g.read()).hexdigest()}  {name}\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
