#!/usr/bin/env python3
"""The strength of Griffith's glass fibres: the numbers of section 4.5 and of lab:tou-griffith-fibres.

usage:
  python3 -I fetch.py            print the table in micrometres and megapascals and the numbers of the lab
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FILE.txt   read the table out of the text of the paper of Katz (pdftotext -layout, arXiv:cond-mat/0008388), write typed-again/ and compare
"""

import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INCH = 25.4  # mm
PSI = 6894.757293168  # Pa


def table():
    with open(os.path.join(HERE, "extract", "fibres.csv"), encoding="utf-8") as f:
        return [(float(r["diameter_mil"]), float(r["stress_psi"])) for r in csv.DictReader(x for x in f if x[0] != "#")]


def fibres():
    """(diameter in micrometres, strength in MPa) of the rod and the nineteen fibres."""
    return [(d * INCH, s * PSI / 1e6) for d, s in table()]


def power(points):
    """The slope of the best straight line on paper with powers of ten on both axes."""
    x, y = [math.log10(d) for d, _ in points], [math.log10(s) for _, s in points]
    a, b = sum(x) / len(x), sum(y) / len(y)
    return sum((u - a) * (v - b) for u, v in zip(x, y)) / sum((u - a) ** 2 for u in x)


def crack(stress, toughness=0.75):
    """The length in micrometres of the crack at the surface that breaks glass at this stress in MPa, shape factor 1."""
    return (toughness / stress) ** 2 / math.pi * 1e6


def checks():
    """The numbers that the chapter prints."""
    f = fibres()
    assert len(f) == 20 and round(power(f), 2) == -0.59 and round(power(f[1:]), 2) == -0.73
    assert (round(f[0][0]), round(f[0][1]), round(f[-1][0], 1), round(f[-1][1])) == (1016, 172, 3.3, 3385)
    assert round(crack(f[0][1]), 1) == 6.1 and round(1000 * crack(f[-1][1])) == 16


def compare(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    part = text[text.index("data on strength of glass fibers"):text.index("data are also surprising")]
    n = [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*\.?\d*", part[part.rindex("sq. inch"):])]
    found = sorted((n[i], n[i + 1]) for i in range(0, len(n) - 1, 2))
    print("the same table" if found == sorted(table()) else "NOT the same table", len(found))
    with open(os.path.join(HERE, "extract", "fibres.csv"), encoding="utf-8") as f:
        head = f.read().split("\n")[:2]
    digits = {d: 3 if d < 0.2 else 2 for d, _ in found}
    with open(os.path.join(HERE, "typed-again", "fibres.csv"), "w", encoding="utf-8") as f:
        f.write("\n".join(head + [f"{d:.{digits[d]}f},{s:.0f}" for d, s in reversed(found)]) + "\n")


def main():
    checks()
    for d, s in fibres():
        print(f"{d:7.1f} um  {s:5.0f} MPa  crack {crack(s):.3g} um")
    f = fibres()
    print(f"slope with the rod {power(f):.3f}, without it {power(f[1:]):.3f}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        compare(sys.argv[1])
    main()
