#!/usr/bin/env python3
"""Table 8 of McDowell, Gregory and Brown (1977): how much of the mineral hydroxylapatite dissolves in water at 37 degrees Celsius.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from math import log10, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "jresv81An2-3p273_A1b.pdf": "https://nvlpubs.nist.gov/nistpubs/jres/81A/jresv81An2-3p273_A1b.pdf",
}
LOG_K = log10(2.35e-59)

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "table8.csv"), newline="", encoding="utf-8") as f:
        return [tuple(float(v) for v in r.values()) for r in csv.DictReader(f)]


def product(ph, calcium, phosphorus):
    """The logarithm of the ion product of Ca5(PO4)3OH, with the Davies equation and no ion pairs."""
    strength = sqrt(3 * calcium / 1000)

    def share(z):
        return 10 ** (-0.5237 * z * z * (strength / (1 + strength) - 0.3 * strength ** 2))

    h, k1, k2, k3 = 10 ** -ph, 10 ** -2.196, 10 ** -7.185, 10 ** -12.19
    one = phosphorus / 1000 / (h / k1 + 1 / share(1) + k2 / h / share(2) + k2 * k3 / h / h / share(3))
    return 5 * log10(calcium / 1000 * share(2)) + 3 * log10(one * k2 * k3 / h / h) + log10(10 ** -13.62 / h)


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    if len(rows) != 9 or [r[0] for r in rows] != sorted((r[0] for r in rows), reverse=True):
        fault("there are not nine rows in the order of the pH")
    for ph, calcium, _, phosphorus, _ in rows:
        off = product(ph, calcium, phosphorus) - LOG_K
        if abs(off) > 0.2:
            fault(f"pH {ph}: the ion product is off by {off:.2f} in the logarithm")
    print(f"from pH {rows[2][0]} to pH {rows[6][0]} the calcium grows {rows[6][1] / rows[2][1]:.2f} times")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
