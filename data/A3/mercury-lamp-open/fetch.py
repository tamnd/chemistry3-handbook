#!/usr/bin/env python3
"""The open file of a fluorescent lamp, and the places of its four mercury lines read by two rules.

usage:
  python3 -I fetch.py --check  read the four lines in the file again and compare them with the extract, without the network
  python3 -I fetch.py --write  write the extract
  python3 -I fetch.py          get the file from Zenodo again and compare it with the copy
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
from itertools import pairwise

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw", "MercuryLampGrating1200Slit25.dat")
OUT = os.path.join(HERE, "extract", "read-lines.csv")
URL = "https://zenodo.org/records/14625451/files/MercuryLampGrating1200Slit25.dat?download=1"
MD5 = "496ad05edb46da58a9e9e5d76b38648a"          # printed on the page of the record
LINES = (435.833, 546.074, 576.960, 579.066)
FIELDS = ("line_nm", "top_nm", "half_from_nm", "half_to_nm", "middle_nm", "width_nm")


def points():
    with open(RAW, encoding="ascii") as f:
        rows = [line.split() for line in f if line.strip()]
    return [float(a) / 10 for a, _ in rows], [float(b) for _, b in rows]


def read(w, y, line):
    """The top: the highest of the means over eleven neighbours. The middle: halfway between the two places where the curve
    crosses half of the height, counted from the lowest value within 1.5 nm."""
    near = [i for i, v in enumerate(w) if abs(v - line) < 1.5]
    mean = {i: sum(y[i - 5:i + 6]) / 11 for i in near}
    top = max(near, key=mean.get)
    foot = min(y[i] for i in near)
    half = (foot + max(y[i] for i in near)) / 2
    peak = max(near, key=lambda i: y[i])
    a = b = peak
    while y[a] > half:
        a -= 1
    while y[b] > half:
        b += 1
    left = w[a] + (half - y[a]) / (y[a + 1] - y[a]) * (w[a + 1] - w[a])
    right = w[b - 1] + (y[b - 1] - half) / (y[b - 1] - y[b]) * (w[b] - w[b - 1])
    return [f"{line:.3f}"] + [f"{v:.2f}" for v in (w[top], left, right, (left + right) / 2, right - left)]


def main():
    if sys.argv[1:] not in ([], ["--check"], ["--write"]):
        print(__doc__)
        return 2
    if not sys.argv[1:]:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "research-reader-fetch"}), timeout=60) as f:
            got = hashlib.md5(f.read()).hexdigest()
        print("the same file" if got == MD5 else f"another file: {got}")
        return got != MD5
    w, y = points()
    rows = [read(w, y, line) for line in LINES]
    text = io.StringIO()
    csv.writer(text, lineterminator="\n").writerows([FIELDS, *rows])
    if sys.argv[1] == "--write":
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text.getvalue())
        print(text.getvalue())
        return 0
    faults = []
    with open(RAW, "rb") as f:
        if hashlib.md5(f.read()).hexdigest() != MD5:
            faults.append("the raw file is not the one of the record")
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text.getvalue():
            faults.append("the extract does not follow from the raw file")
    steps = [b - a for a, b in pairwise(w)]
    if len(w) != 11441 or min(steps) <= 0 or max(steps) > 0.026:
        faults.append("the number of points or the step is not as CITATION.md says")
    print("\n".join(faults) or f"{len(w)} points from {w[0]:.1f} to {w[-1]:.1f} nm, four lines, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
