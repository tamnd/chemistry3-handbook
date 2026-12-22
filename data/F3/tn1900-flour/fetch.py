#!/usr/bin/env python3
"""Copper in wholemeal flour: 24 results, from example E22 of NIST Technical Note 1900, page 70.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from math import sqrt
from statistics import mean, median, stdev

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "NIST.TN.1900.pdf": "https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1900.pdf",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def same(what, value, printed, digits):
    """The value, rounded as the source prints it, has to be the printed one."""
    if abs(value - printed) > 0.501 * 10 ** -digits:
        fault(f"{what}: {value:.{digits + 2}f}, and the source prints {printed:.{digits}f}")
    else:
        print(f"{what}: {value:.{digits + 2}f}, printed {printed:.{digits}f}")


def check():
    x = [float(r["copper_ug_per_g"]) for r in table("flour")]
    if len(x) != 24:
        fault(f"{len(x)} results and not 24")
    same("mean in ug/g", mean(x), 4.28, 2)
    same("standard deviation", stdev(x), 5.3, 1)
    same("standard uncertainty of the mean", stdev(x) / sqrt(24), 1.08, 2)
    # Huber: each result farther than 1.5 S from the centre counts as if it stood at 1.5 S, with S = 1.4826 MAD
    centre = median(x)
    width = 1.5 * 1.4826 * median(abs(v - centre) for v in x)
    for _ in range(200):
        centre = mean(min(max(v, centre - width), centre + width) for v in x)
    same("centre by the method of Huber", centre, 3.21, 2)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-22; compare the numbers by eye")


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
