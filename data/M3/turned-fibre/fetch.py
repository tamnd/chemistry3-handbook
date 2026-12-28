#!/usr/bin/env python3
"""Carbon fibre in resin, pulled at nine angles to the fibre: the numbers of section 12.3 and of the figure turn-the-fibre.

usage:
  python3 -I fetch.py            print the nine bars in megapascals, the modulus from the readings and the modulus of the formula
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FILE.txt   read the table out of the text of the report (pdftotext -layout), write typed-again/ and compare
"""

import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ANGLES = (0, 5, 10, 15, 30, 45, 60, 75, 90)
E1, E2, G12, NU12 = 210.0, 7.3, 5.15, 0.26  # GPa, GPa, GPa and a pure number: the layer in Table IV of the report
KSI = 6.894757293168  # MPa


def rows(folder="extract"):
    with open(os.path.join(HERE, folder, "pulls.csv"), encoding="utf-8") as f:
        return [tuple(float(v) for v in r.values()) for r in csv.DictReader(x for x in f if x[0] != "#")]


def bars():
    """(angle in degrees, breaking stress in MPa, strain at the break in percent) of the nine bars."""
    return [(a, 10 * s, e) for a, s, _, e in rows()]


def modulus(angle, e1=E1, e2=E2, g=G12, nu=NU12):
    """The modulus in GPa of a layer that is pulled at this angle to its fibres."""
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return 1 / (c**4 / e1 + s**4 / e2 + (1 / g - 2 * nu / e1) * c * c * s * s)


def half():
    """The angle at which half of the modulus along the fibre is left."""
    a, b = 0.0, 45.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if modulus(m) > E1 / 2 else (a, m)
    return a


def checks():
    """The numbers that the chapter prints."""
    for _, s, ksi, _ in rows():
        assert abs(10 * s - ksi * KSI) < 0.5 + 0.05 * KSI, "the two units of the table do not agree"
    b = bars()
    assert [round(s) for _, s, _ in b] == [563, 381, 343, 198, 87, 52, 39, 31, 28]
    assert [round(modulus(a), 1) for a in ANGLES] == [210.0, 162.8, 97.9, 59.7, 21.2, 12.0, 8.8, 7.6, 7.3]
    assert round(half(), 1) == 9.3
    ratio = [s / e / 10 / modulus(a) for a, s, e in b]
    assert 1.04 < min(ratio) < 1.06 and 1.23 < max(ratio) < 1.26


def compare(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    number = r"\d*\.\d+"
    t = text[text.index("TABLE III."):]
    t = t[:t.index("TABLE IV")] if "TABLE IV" in t else t[:6000]
    t = re.sub(r"(\d) \. (\d)", r"\1.\2", t)
    first = re.search(rf"A-0\s+0\s+({number})\S*\s+({number})", t)
    second = re.search(rf"A-5\s+5\s+({number})\s+({number})", t)
    rest = t[re.search(r"\n\s+90\.?\n", t).end():].split("\n")
    lines = [re.findall(number, x) for x in rest if re.findall(number, x)]
    stress = [first[1], second[1]] + [x[0] for x in lines[:7]]
    ksi = [first[2], second[2]] + [x[0] for x in lines[7:14]]
    part = text[text.index("TABLE I."):text.index("TABLE II.")].replace("a", "8").replace(".l", ".1")
    strain = [re.search(rf"A-\s?{a}\s+\S+\s+(0?\.\d+)", part)[1] for a in ANGLES]
    found = [(float(a), float(s), float(k), float(e)) for a, s, k, e in zip(ANGLES, stress, ksi, strain)]
    print("the same table" if found == rows() else "NOT the same table", len(found))
    with open(os.path.join(HERE, "extract", "pulls.csv"), encoding="utf-8") as f:
        head = f.read().split("\n")[:2]
    with open(os.path.join(HERE, "typed-again", "pulls.csv"), "w", encoding="utf-8") as f:
        f.write("\n".join(head + [f"{a:.0f},{s:.1f},{k:.1f},{e:.3f}" for a, s, k, e in found]) + "\n")


def main():
    checks()
    print("angle  break MPa  strain %  stress/strain GPa  formula GPa")
    for a, s, e in bars():
        print(f"{a:5.0f}  {s:9.0f}  {e:8.3f}  {s / e / 10:17.1f}  {modulus(a):11.1f}")
    print(f"half of the modulus is left at {half():.2f} degrees")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        compare(sys.argv[1])
    main()
