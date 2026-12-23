#!/usr/bin/env python3
"""Tables of Bodenstein and Lind, 1907: get the images of the seven pages and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the images of the pages to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "https://archive.org/download/sim_zeitschrift_physikalische_chemie_1907_57/page/n{}_w1000.jpg"
SCAN = 5                                       # the image of page p has the number p + 5
PAGES = (177, 179, 181, 182, 187, 188, 190)
NAMES = ("series-301", "bromide-first", "constants", "iodine", "foreign-gases")
M = 5.0                                        # the constant m of the paper

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the page images."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def constant(a, b, t, x, steps=400):
    """k of the law of the paper from one reading: the integral of (m + u/(b - u)) / ((a - u) sqrt(b - u)) from 0 to x, over t."""
    def g(u):
        return (M + u / (b - u)) / ((a - u) * math.sqrt(b - u))
    h = x / steps
    odd, even = sum(g(i * h) for i in range(1, steps, 2)), sum(g(i * h) for i in range(2, steps, 2))
    return h / 3 * (g(0) + g(x) + 4 * odd + 2 * even) / t


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    worst = 0
    for r in table("extract", "series-301"):
        k = constant(*(float(r[c]) for c in ("a", "b", "t_min", "x")))
        worst = max(worst, abs(k - float(r["k"])))
        if abs(k - float(r["k"])) > 0.0035:
            fault(f"series {r['series']} at {r['t_min']} min: k is {k:.4f} and the page has {r['k']}")
    print(f"k computed again from each reading: the largest distance from the printed k is {worst:.4f}")
    for r in table("extract", "iodine"):
        if abs(float(r["t_min"]) / float(r["t_free_min"]) - float(r["ratio"])) > 0.16:
            fault(f"iodine {r['I2']}: the ratio does not fit")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = sums()
    for page in PAGES:
        path = os.path.join(out, f"p{page}.jpg")
        if not os.path.exists(path):
            request = urllib.request.Request(IMAGE.format(page + SCAN), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(3)
        if sha256(path) != want.get(f"p{page}.jpg"):
            fault(f"p{page}.jpg is not the image of 2026-12-23; compare the numbers by eye")
    print(f"{len(PAGES)} page images in {out}")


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
