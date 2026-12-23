#!/usr/bin/env python3
"""Vitamin C in serum, nine laboratories, winter 2013 (Round Robin 38, NIST IR 7880-41, page G2): check the typed table.

usage:
  python3 -I fetch.py DIR       download the report to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"NIST.IR.7880-41.pdf": "https://nvlpubs.nist.gov/nistpubs/ir/2014/NIST.IR.7880-41.pdf"}
LOW, HIGH = 15.4, 46.2                # the reference values of the two control sera, in micromoles in a litre
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "results.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(name, found, printed, by):
    if abs(found - printed) > by:
        fault(f"{name} is {found:.3f} and not {printed}")


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    if len(rows) != 9:
        fault("not nine laboratories")
    # The averages and standard deviations that the report prints below its columns.
    for name, mean, sd in (("cs3", 15.9, 3.1), ("cs4", 47.7, 5.3), ("s2", 24.0, 2.6), ("s3", 32.4, 3.7), ("s4", 58.4, 6.3),
                           ("c2", 23.3, 1.0), ("c3", 31.4, 1.5), ("c4", 56.5, 2.4)):
        v = [float(r[name]) for r in rows]
        near(f"the average of {name}", statistics.mean(v), mean, 0.055)
        near(f"the standard deviation of {name}", statistics.stdev(v), sd, 0.06)
    mended = []
    for r in rows:
        b = (float(r["cs4"]) - float(r["cs3"])) / (HIGH - LOW)
        a = float(r["cs3"]) - b * LOW
        near(f"b of {r['lab']}", b, float(r["b"]), 0.011)
        near(f"a of {r['lab']}", a, float(r["a"]), 0.35)       # the report used values with more digits
        mended.append((float(r["s4"]) - a) / b)
        near(f"the corrected S38:4 of {r['lab']}", mended[-1], float(r["c4"]), 0.35)
    raw = [float(r["s4"]) for r in rows]
    for name, v in (("S38:4 as reported", raw), ("S38:4 corrected from the printed values", mended)):
        m, s = statistics.mean(v), statistics.stdev(v)
        print(f"{name}: mean {m:.1f}, median {statistics.median(v):.1f}, s {s:.1f} umol/L, {100 * s / m:.1f} percent")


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
