#!/usr/bin/env python3
"""The numbers of two invented reports for the lab "Two Reports and a Red Pen" of Chapter 5 of P9, with the repaired yields.

usage:
  python3 -I fetch.py            compute the repaired yields and compare the two files (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

Nobody measured these numbers. They were chosen so that each report misses one correction. The program needs no network.
"""

import csv
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REFERENCE = (0.60, 0.03)
ONE = [("reference R", "2.00", "3.00", "0.06"), ("substance S", "0.25", "0.55", "0.01")]
TWO = [("2", "10.0", "3.1"), ("4", "20.0", "5.6"), ("8", "40.0", "8.8")]
FILES = {"report-1.csv": [("cell", "absorbance_365_nm", "product_umol", "doubt_umol"), *ONE],
         "report-2.csv": [("minutes", "photons_taken_umol", "product_umol"), *TWO]}


def main():
    for name, rows in FILES.items():
        out = io.StringIO()
        csv.writer(out, lineterminator="\n").writerows(rows)
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out.getvalue())
        with open(path, encoding="utf-8") as f:
            if f.read() != out.getvalue():
                sys.exit(f"extract/{name} differs")
        print(f"{name}: ok")
    taken = [1 - 10 ** -float(r[1]) for r in ONE]
    n = [float(r[2]) for r in ONE]
    phi = REFERENCE[0] * (n[1] / taken[1]) / (n[0] / taken[0])
    doubt = phi * math.sqrt((REFERENCE[1] / REFERENCE[0]) ** 2 + 2 * 0.02 ** 2)
    print(f"report 1: {REFERENCE[0] * n[1] / n[0]:.2f} becomes {phi:.3f} with a doubt of {doubt:.3f}")
    t, y = [float(r[0]) for r in TWO], [float(r[2]) / float(r[1]) for r in TWO]
    mt, my = sum(t) / 3, sum(y) / 3
    slope = sum((a - mt) * (b - my) for a, b in zip(t, y)) / sum((a - mt) ** 2 for a in t)
    print(f"report 2: mean {my:.2f}, line {my - slope * mt:.3f} {slope:+.4f} t")


if __name__ == "__main__":
    main()
