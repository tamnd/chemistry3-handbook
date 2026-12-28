#!/usr/bin/env python3
"""Bands of carbon monoxide on metals: single values with their sources, and what follows from them.

usage:
  python3 -I fetch.py            work everything out and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

Each band was typed twice, in two tables with a different order. The program stops if they differ. From a band it works out the stiffness of a
spring between one carbon and one oxygen atom that swing by themselves, k = m (2 pi c w)^2, and the straight line through five complexes.
The program needs no network and no other package.
"""

import csv
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIGHT = 2.99792458e10                                                   # cm/s, exact
DALTON = 1.66053906660e-27                                              # kg
C12, C13, O16 = 12.0, 13.0033548378, 15.9949146196                      # masses of the atoms in u

# substance | shape | CO | charge | electrons of the metal's side | band in the infrared, cm-1 | source
FIRST = """
CO|free|1|0||2143|nistcovib2026
[Fe(CO)6]2+|octahedron|6|2|18|2204|berg2025
[Mn(CO)6]+|octahedron|6|1|18|2098|eliasmetalcarbonyls
Cr(CO)6|octahedron|6|0|18|2000|eliasmetalcarbonyls
[V(CO)6]-|octahedron|6|-1|18|1860|eliasmetalcarbonyls
[Ti(CO)6]2-|octahedron|6|-2|18|1747|eliasmetalcarbonyls
[Cr(CO)6]+|octahedron|6|1|17|2094|bohnenberger2019
V(CO)6|octahedron|6|0|17|1976|eliasmetalcarbonyls
Ni(CO)4|tetrahedron|4|0|18|2057|schmitt2021
[Co(CO)4]-|tetrahedron|4|-1|18|1890|eliasmetalcarbonyls
[Fe(CO)4]2-|tetrahedron|4|-2|18|1815|eliasmetalcarbonyls
"""
# the same bands, typed a second time from the sources, from the lowest up
SECOND = """
1747 [Ti(CO)6]2-
1815 [Fe(CO)4]2-
1860 [V(CO)6]-
1890 [Co(CO)4]-
1976 V(CO)6
2000 Cr(CO)6
2057 Ni(CO)4
2094 [Cr(CO)6]+
2098 [Mn(CO)6]+
2143 CO
2204 [Fe(CO)6]2+
"""
# where the CO sits | example | band | the range of the lecture, low and high
PLACES = """
one metal|[CpFe(CO)2]2|2018|1850|2120
two metals|[CpFe(CO)2]2|1826|1700|1850
three metals|Cp4Fe4(CO)4|1620|1620|1730
"""
PLACES_AGAIN = {"one metal": (2018, 1850, 2120), "two metals": (1826, 1700, 1850), "three metals": (1620, 1620, 1730)}
# molybdenum with three CO at right angles and three equal neighbours: neighbour | the high band | the low band
FAC = """
PF3|2090|2055
PCl3|2040|1991
P(OCH3)3|1977|1888
PPh3|1934|1835
CH3CN|1915|1783
dien|1898|1758
pyridine|1888|1746
"""
FAC_AGAIN = "1746 1888 pyridine, 1758 1898 dien, 1783 1915 CH3CN, 1835 1934 PPh3, 1888 1977 P(OCH3)3, 1991 2040 PCl3, 2055 2090 PF3"


def reduced(carbon=C12):
    return carbon * O16 / (carbon + O16)


def stiffness(band):
    """N/m for a pair of atoms 12C and 16O."""
    return reduced() * DALTON * (2 * math.pi * LIGHT * band) ** 2


def heavy():
    """The factor by which a band moves when each 12C becomes 13C."""
    return math.sqrt(reduced() / reduced(C13))


def line(points):
    """The straight line with the smallest sum of squares through (x, y): height at zero and slope."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return my - slope * mx, slope


def rows(text):
    return [r.split("|") for r in text.strip().splitlines()]


def tables():
    first = rows(FIRST)
    second = {r.split(" ", 1)[1]: r.split(" ", 1)[0] for r in SECOND.strip().splitlines()}
    if {r[0]: r[5] for r in first} != second:
        raise SystemExit("the two tables of bands differ")
    if {r[0]: tuple(map(int, r[2:])) for r in rows(PLACES)} != PLACES_AGAIN:
        raise SystemExit("the two tables of places differ")
    if {(r[0], r[1], r[2]) for r in rows(FAC)} != {(n, a, e) for e, a, n in (x.split(" ", 2) for x in FAC_AGAIN.split(", "))}:
        raise SystemExit("the two tables of three CO differ")
    five = [(int(r[3]), int(r[5])) for r in first if r[1] == "octahedron" and r[4] == "18"]
    zero, slope = line(five)
    free = stiffness(2143)
    bands = [["substance", "shape", "co", "charge", "electrons", "band_per_cm", "source", "stiffness_n_per_m", "share_of_free_co",
              "band_with_carbon_13", "band_of_the_line", "off_the_line"]]
    for name, shape, co, charge, electrons, band, source in first:
        w = int(band)
        on = zero + slope * int(charge) if shape == "octahedron" else None
        bands.append([name, shape, co, charge, electrons, band, source, f"{stiffness(w):.0f}", f"{stiffness(w) / free:.3f}",
                      f"{w * heavy():.0f}", "" if on is None else f"{on:.1f}", "" if on is None else f"{w - on:.1f}"])
    places = [["co_sits_on", "example", "band_per_cm", "range_from", "range_to", "stiffness_n_per_m", "share_of_free_co"]]
    for where, name, band, low, high in rows(PLACES):
        places.append([where, name, band, low, high, f"{stiffness(int(band)):.0f}", f"{stiffness(int(band)) / free:.3f}"])
    fac = [["neighbour", "high_band", "low_band", "mean", "gap", "stiffness_n_per_m"]]
    for name, a, e in rows(FAC):
        a, e = int(a), int(e)
        fac.append([name, a, e, f"{(a + 2 * e) / 3:.0f}", a - e, f"{(stiffness(a) + 2 * stiffness(e)) / 3:.0f}"])
    return {"bands.csv": bands, "places.csv": places, "three-co.csv": fac}, (zero, slope)


def main():
    bad = 0
    out, (zero, slope) = tables()
    for name, table in out.items():
        text = io.StringIO()
        csv.writer(text, lineterminator="\n").writerows(table)
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text.getvalue())
        with open(path, encoding="utf-8") as f:
            if f.read() != text.getvalue():
                print(f"{name}: not the same as the calculation")
                bad = 1
    print(f"line through five: {zero:.1f} per cm at the charge 0, {slope:.1f} more for each charge; heavy carbon: factor {heavy():.4f}")
    return bad


if __name__ == "__main__":
    sys.exit(main())
