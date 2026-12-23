#!/usr/bin/env python3
"""A check standard of the kilogram calibrations at NIST, 1975 to 1988: get MASS.DAT, write the table, and check the numbers of the book.

usage:
  python3 -I fetch.py DIR           download the file to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   download, and write extract/ again
"""

import csv
import hashlib
import math
import os
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = "MASS.DAT"
SOURCES = {FILE: "https://www.itl.nist.gov/div898/handbook/datasets/MASS.DAT"}
TABLE = os.path.join(HERE, "extract", "values.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def extract(path):
    """The table of extract/ as text: the date and the value of each row of the file."""
    out = ["year,value_mg"]
    with open(path, encoding="ascii") as f:
        for line in f:
            p = line.split()
            if len(p) == 6 and p[0][0].isdigit():
                if (p[1], p[3], p[5]) != ("41.", "12.", "41."):
                    fault("a row belongs to another standard, balance or design: " + line.strip())
                out.append(f"{1900 + float(p[0]):.3f},{float(p[2]):.5f}")
    return "\n".join(out) + "\n"


def near(name, found, printed, by):
    if abs(found - printed) > by:
        fault(f"{name} is {found:.5f} and not {printed}")


def check():
    with open(TABLE, newline="", encoding="utf-8") as f:
        rows = [(float(r["year"]), float(r["value_mg"])) for r in csv.DictReader(f)]
    if any(a[0] > b[0] for a, b in zip(rows, rows[1:], strict=False)):
        fault("the dates do not follow each other")
    old = [v for t, v in rows if t < 1985]
    new = [v for t, v in rows if t >= 1985]
    if (len(rows), len(old), len(new)) != (217, 99, 118):
        fault("the table has not 99 values before 1985 and 118 after")
    middle, s = statistics.mean(old), statistics.stdev(old)
    near("the middle", middle, -19.4785, 0.0001)
    near("the standard deviation", s, 0.03065, 0.00001)         # the page of the handbook prints 0.03065 mg
    near("the shift", statistics.mean(new) - middle, 0.0257, 0.0001)
    out = [t for t, v in rows if abs(v - middle) > 3 * s]
    if len(out) != 2:
        fault("not two values lie outside the limits")
    mean, limit, first, count = middle, 3 * s * math.sqrt(0.2 / 1.8), None, 0
    for t, v in rows:
        if t >= 1985:
            mean = 0.2 * v + 0.8 * mean
            if abs(mean - middle) > limit:
                count += 1
                first = first or t
    if (count, first) != (47, 1986.513):
        fault(f"the mean with a memory is outside {count} times, first at {first}")
    print(f"{len(rows)} values; to the end of 1984 the mean is {middle:.4f} mg with s {s:.5f} mg; later {statistics.mean(new) - middle:+.4f} mg")
    print(f"outside three s: {out}; the mean with a memory is outside {count} times, first at {first}")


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
                fault(f"{name} is not the file of 2026-12-23")
    return os.path.join(out, FILE)


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        text = extract(fetch(args[0]))
        if write:
            with open(TABLE, "w", encoding="utf-8") as f:
                f.write(text)
        else:
            with open(TABLE, encoding="utf-8") as f:
                if f.read() != text:
                    fault("extract/values.csv is not what the file gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
