#!/usr/bin/env python3
"""Bars that tired, cracks that grew and bars that crept: the numbers of M3 Chapter 13.

usage:
  python3 -I fetch.py            print the tables in SI units and the numbers of the chapter
  python3 -I fetch.py --check    check the numbers of the chapter; no network
  python3 -I fetch.py FILE.txt   look for each typed number in the text of a report (pdftotext -layout) and print those that are not there
"""

import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PSI = 6.894757293168e-3  # MPa
LONG_TON = 15.44425633670  # MPa for one long ton on a square inch
NAMES = ("lives", "ten-bars", "two-stresses", "crack-growth", "rupture", "lead", "plastic")
R = 8.314462618


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def lives(alloy, ratio="-1.00", ends=("critical",)):
    """(loads, highest stress in MPa) of the bars of one alloy."""
    return [(int(r["loads"]), int(r["highest_stress_psi"]) * PSI) for r in table("lives") if r["alloy"] == alloy and r["ratio"] == ratio and r["end"] in ends]


def ten(alloy, finish="electro"):
    return [int(r["loads"]) for r in table("ten-bars") if r["alloy"] == alloy and r["finish"] == finish]


def growth(alloy="2024-T3"):
    """(loads, half length of the crack in mm), with the start."""
    return [(0, 2.54)] + [(int(r["loads"]), float(r["half_length_mm"])) for r in table("crack-growth") if r["alloy"] == alloy]


def rupture():
    """(temperature in kelvin, stress in MPa, hours)."""
    return [(float(r["temperature_c"]) + 273.15, float(r["stress_tons"]) * LONG_TON, float(r["hours"])) for r in table("rupture")]


def lead():
    """(minutes, strain in ten-thousandths, load in kg)."""
    return [(float(r["minutes"]), float(r["strain_in_ten_thousandths"]), float(r["load_kg"])) for r in table("lead")]


def plastic(material):
    return [(float(r["temperature_c"]) + 273.15, float(r["hours"])) for r in table("plastic") if r["material"] == material]


def power(points):
    """The best line stress = A N^b on paper with powers of ten; the squares of the distances are taken in the stress."""
    x, y = [math.log10(n) for n, _ in points], [math.log10(s) for _, s in points]
    a, b = sum(x) / len(x), sum(y) / len(y)
    m = sum((u - a) * (v - b) for u, v in zip(x, y)) / sum((u - a) ** 2 for u in x)
    return 10 ** (b - m * a), m


def life(stress, line):
    return (stress / line[0]) ** (1 / line[1])


def larson(temperature, hours, constant=20):
    return temperature * (math.log10(hours) + constant)


def checks():
    """The numbers that the chapter prints."""
    a, s = power(lives("24S-T3")), power(lives("SAE 4130"))
    assert (round(a[1], 3), round(s[1], 3)) == (-0.156, -0.077)
    assert round(0.9 ** (1 / a[1]), 2) == 1.97 and round(0.9 ** (1 / s[1]), 1) == 3.9
    assert round(life(200, a), -3) == 419000 and round(life(250, a), -3) == 100000
    five = power(lives("24S-T3", ends=("critical", "outside")))
    assert abs(five[1] + 0.1285) < 1e-4
    four = [n for n, _ in lives("24S-T3", "0.02")]
    assert (min(four), max(four)) == (15900, 43000) and round(max(four) / min(four), 1) == 2.7
    e, b = ten("24S-T3"), ten("75S-T6")
    assert len(e) == len(b) == 10 and round(sum(e) / 10) == 121560 and round(sum(b) / 10) == 102480
    assert round(max(e) / min(e), 1) == 2.5 and round(max(b) / min(b), 1) == 6.7
    g = growth()
    first, last = 2.54e6 / g[1][0], 5.08e6 / (g[-1][0] - g[-2][0])
    assert round(first) == 18 and round(last) == 847
    assert round(g[1][0] / g[-1][0], 2) == 0.49
    r = {(round(t - 273.15), round(p / LONG_TON)): h for t, p, h in rupture()}
    assert r[650, 16] == 13386 and r[700, 16] == 1735 and r[750, 16] == 230
    v = plastic("virgin")
    assert round(v[0][1] / v[2][1], 1) == 6.7


def compare(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = re.sub(r"(?<=\d)[ ,.](?=\d{3}\b)", "", f.read())
    seen = set(re.findall(r"\d+", text))
    for name in NAMES[:-1]:
        key = {"rupture": "hours", "two-stresses": "second_loads", "lead": None}.get(name, "loads")
        if key:
            want = [r[key] for r in table(name)]
            print(f"{name}: {len(want)} numbers, not in this text:", [w for w in want if w not in seen])


def main():
    checks()
    for alloy in ("24S-T3", "SAE 4130"):
        line = power(lives(alloy))
        print(alloy, [(n, round(s, 1)) for n, s in lives(alloy)], f"stress = {line[0]:.0f} N^{line[1]:.3f}")
    print("crack, loads and mm:", growth())
    for t, p, h in rupture():
        print(f"{t:.0f} K {p:5.0f} MPa {h:6.0f} h  number of Larson and Miller {larson(t, h):.0f}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        compare(sys.argv[1])
    elif len(sys.argv) > 1:
        checks()
    else:
        main()
