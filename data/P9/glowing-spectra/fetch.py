#!/usr/bin/env python3
"""Curves of three glowing proteins from FPbase, the open data base of fluorescent proteins.

usage:
  python3 -I fetch.py DIR       get the curves into DIR, make the table again, and compare it with extract/curves.csv
  python3 -I fetch.py --write DIR   the same, and write extract/curves.csv from the files in DIR
  python3 -I fetch.py --check   check the table and the numbers of the chapter, without the network
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "curves.csv")
SITE = "https://www.fpbase.org/spectra_csv/?q="
# name of the column in the file of the site: protein, side
FILES = {
    "17,18": {"EGFP ex": ("EGFP", "in"), "EGFP em": ("EGFP", "out")},
    "1745,1746,6551,7185,1601,1602": {
        "mTurquoise2 ex": ("mTurquoise2", "in"),
        "mTurquoise2 em": ("mTurquoise2", "out"),
        "mVenus ex": ("mVenus", "in"),
        "mVenus em": ("mVenus", "out"),
    },
}
# protein: top of the way in, top of the way out, where the two curves cross (nm)
EXPECT = {"EGFP": (489, 511, 500.6), "mTurquoise2": (435, 475, 464.9), "mVenus": (515, 529, 521.3)}
HEAD = "# Height of the curve with its highest point set to 1. in = excitation spectrum, out = spectrum of the glow. From FPbase, read on 2026-12-28."


def rows_from(folder):
    out = []
    for numbers, columns in FILES.items():
        path = os.path.join(folder, "curves-" + numbers.replace(",", "-") + ".csv")
        if not os.path.exists(path):
            with urllib.request.urlopen(SITE + numbers, timeout=60) as answer, open(path, "wb") as f:
                f.write(answer.read())
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                for column, (protein, side) in columns.items():
                    if row[column]:
                        out.append((protein, side, int(float(row["wavelength"])), f"{float(row[column]):.4f}"))
    return sorted(out)


def read():
    with open(TABLE, newline="") as f:
        lines = [x for x in f if not x.startswith("#")]
    return [(r["protein"], r["side"], int(r["wavelength_nm"]), r["height"]) for r in csv.DictReader(lines)]


def curve(rows, protein, side):
    return [(w, float(h)) for p, s, w, h in rows if (p, s) == (protein, side)]


def crossing(a, b):
    a, b = dict(a), dict(b)
    both = sorted(set(a) & set(b))
    top_in, top_out = max(a, key=a.get), max(b, key=b.get)
    for x, y in zip(both, both[1:]):
        if top_in <= x < top_out and (a[x] - b[x]) >= 0 > (a[y] - b[y]):
            d0, d1 = a[x] - b[x], a[y] - b[y]
            return x + d0 / (d0 - d1)
    return None


def check(rows):
    faults = 0
    for protein, (i, o, c) in EXPECT.items():
        a, b = curve(rows, protein, "in"), curve(rows, protein, "out")
        top_in, top_out = max(a, key=lambda p: p[1])[0], max(b, key=lambda p: p[1])[0]
        cross = crossing(a, b)
        good = (top_in, top_out) == (i, o) and abs(cross - c) < 0.15
        faults += not good
        print(f"{protein}: in {top_in}, out {top_out}, crossing {cross:.1f} nm", "" if good else "FAULT")
    return faults


def main(arguments):
    if arguments == ["--check"]:
        return check(read())
    if len(arguments) not in (1, 2):
        print(__doc__)
        return 2
    rows = rows_from(arguments[-1])
    if arguments[0] == "--write":
        with open(TABLE, "w", newline="") as f:
            f.write(HEAD + "\n")
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["protein", "side", "wavelength_nm", "height"])
            w.writerows(rows)
    same = rows == sorted(read())
    print("the same as extract/curves.csv" if same else "FAULT: not the same as extract/curves.csv")
    return check(rows) + (not same)


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
