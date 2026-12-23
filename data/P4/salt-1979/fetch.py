#!/usr/bin/env python3
"""Tables of Ahmed, Uddin and Jafri, 1979: get the scan of the paper and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = ("https://pjsir.org/multidisciplinary-archive/Volume%2022%201979/Issue%203/"
        "Article%203%20Vol%2022%20Issue%203%201978.pdf")
NAMES = ("table-2", "table-3")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the scan."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    for name in NAMES:
        first = table("extract", name)
        if first != table("typed-again", name):
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first) - 1} rows, typed two times")
    rows = [[float(v) for v in r] for r in table("extract", "table-2")[1:]]
    x, y = [math.sqrt(r[0]) for r in rows], [math.log10(r[1]) for r in rows]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    print(f"slope of lg k against the root of I at 25 °C: {slope:.3f}")
    if abs(slope - 1.215) > 0.001:
        fault("the slope is not the one of the chapter")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "ahmed1979.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(SCAN, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums().get("ahmed1979.pdf"):
        fault("this is not the scan of 2026-12-23; compare the numbers by eye")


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
