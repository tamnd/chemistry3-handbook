#!/usr/bin/env python3
"""Fat in 45 samples of human milk by two methods, from example E31 of NIST Technical Note 1900, Exhibit 45, page 85.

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
from statistics import mean, stdev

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
    rows = [(float(r["glycerol_g_per_100mL"]), float(r["gerber_g_per_100mL"])) for r in table("milk")]
    if len(rows) != 45:
        fault(f"{len(rows)} samples and not 45")
    a, b = zip(*rows)
    ma, mb = mean(a), mean(b)
    r = sum((x - ma) * (y - mb) for x, y in rows) / sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    gaps = [x - y for x, y in rows]
    same("correlation of the two methods", r, 0.998, 3)
    same("mean difference in g/100 mL", mean(gaps), 0.00, 2)
    same("two standard deviations of the difference", 2 * stdev(gaps), 0.17, 2)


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
