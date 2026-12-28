#!/usr/bin/env python3
"""The account of a leaf: single numbers with their sources, three house plants, and sunlight by bands of colour.

usage:
  python3 -I fetch.py DIR       get the spectrum into DIR, and compare sunlight.csv with it
  python3 -I fetch.py --write DIR   the same, and write extract/
  python3 -I fetch.py --check   check the tables only, without the network

The numbers of the papers were typed from their text and tables. The rest is computed from them.
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://raw.githubusercontent.com/pvlib/pvlib-python/2d0ed71e1308293b3081979404f8e90f2f2dde1e/pvlib/data/ASTMG173.csv"
NAHC = 6.02214076e23 * 6.62607015e-34 * 299792458.0 * 1e9 / 1000     # kJ nm for one mole of photons
EDGES = (280, 400, 450, 500, 550, 600, 650, 700, 750, 800, 900, 1000, 1200, 1500, 2000, 2500, 4000)
G_STORED = 480.0           # kJ for one mole of O2, rounded, Volume B2
faults = []

#        name, value, error, unit, kind, source
VALUES = [
    ("O2 for each absorbed photon, 37 plants with C3", 0.106, 0.001, "mol/mol", "measured", "bjorkman1987"),
    ("O2 for each absorbed photon, five plants with C4", 0.0692, 0.004, "mol/mol", "measured", "bjorkman1987"),
    ("share of the photons that open traps use, 44 plants", 0.832, 0.004, "1", "measured", "bjorkman1987"),
    ("share of a white lamp that one lettuce leaf takes", 0.838, "", "1", "measured", "zhen2020"),
    ("share of a red and blue lamp that one lettuce leaf takes", 0.927, "", "1", "measured", "zhen2020"),
    ("yield of glow of chlorophyll a in ether", 0.32, "", "1", "measured", "omlcchlorophylla2026"),
    ("lifetime of the glow of a wheat leaf at work", 560, 30, "ps", "measured", "noble2017"),
    ("lifetime of the glow of a wheat leaf with its traps blocked", 2000, 440, "ps", "measured", "noble2017"),
    ("largest share of sunlight that plants with C3 can store", 0.046, "", "1", "computed there", "zhu2008"),
    ("largest share of sunlight that plants with C4 can store", 0.06, "", "1", "computed there", "zhu2008"),
    ("best share as hydrogen of 100 m2 of panels", 0.0076, "", "1", "measured", "nishiyama2021"),
]
PLANTS = [["plant", "quantity", "value", "error", "unit"]]
for _name, _rows in {
    "Neon": ((20.69, 2.29), (0.58, 0.13), (4.58, 0.27), (0.026, 0.001), (0.082, 0.003), (1.35, 0.03)),
    "Golden": ((9.91, 3.17), (0.38, 0.10), (5.01, 0.28), (0.043, 0.003), (0.090, 0.004), (2.97, 0.25)),
    "Jade": ((8.81, 2.35), (0.45, 0.11), (9.00, 0.77), (0.053, 0.002), (0.125, 0.010), (2.85, 0.17)),
}.items():
    _what = (
        ("light at which gain and loss are equal", "umol photons/(m2 s)"),
        ("CO2 given off in the dark", "umol/(m2 s)"),
        ("CO2 taken at 1200 umol photons/(m2 s)", "umol/(m2 s)"),
        ("CO2 for each photon in weak light", "mol/mol"),
        ("share of the photons that work in photosystem II at 1200", "1"),
        ("NPQ at 1200", "1"),
    )
    for (_q, _u), (_v, _e) in zip(_what, _rows, strict=True):
        PLANTS.append([_name, _q, _v, _e, _u])


def fault(text):
    faults.append(text)
    print("fault:", text)


def load(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def cells(rows):
    return [[str(x) for x in r] for r in rows]


def values():
    return [["what", "value", "error", "unit", "kind", "source"], *VALUES]


def account():
    """From a photon to sugar: kJ for one mole of O2, and the share that is stored."""
    rows = [["light", "kJ_per_mol_photons", "photons_per_O2", "kJ_light_per_O2", "stored_percent"]]
    for name, kj in (("red 680 nm", NAHC / 680), ("red 660 nm", NAHC / 660), ("blue 450 nm", NAHC / 450), ("visible sunlight", VISIBLE)):
        for n in (8.0, 1 / 0.106):
            rows.append([name, f"{kj:.1f}", f"{n:.2f}", f"{n * kj:.0f}", f"{100 * G_STORED / (n * kj):.1f}"])
    return rows


def bands(path):
    """The power and the photons of each band, by the rule of trapezoids. Light at 4000 nm is the last of the file."""
    w, p = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            try:
                a, _, g = (float(x) for x in r[:3])
            except ValueError:
                continue
            w.append(a)
            p.append(g)
    rows = [["from_nm", "to_nm", "W_m2", "mmol_photons_m2_s"]]
    for a, b in zip(EDGES, EDGES[1:], strict=False):
        power = mole = 0.0
        for i in range(len(w) - 1):
            if a <= w[i] and w[i + 1] <= b:
                d = w[i + 1] - w[i]
                power += d * (p[i] + p[i + 1]) / 2
                mole += d * (p[i] * w[i] + p[i + 1] * w[i + 1]) / 2 / (NAHC * 1000)
        rows.append([a, b, f"{power:.2f}", f"{1000 * mole:.4f}"])
    return rows


def visible(rows):
    """The mean energy of a mole of photons from 400 to 700 nm, in kJ."""
    part = [r for r in rows[1:] if float(r[0]) >= 400 and float(r[1]) <= 700]
    return sum(float(r[2]) for r in part) / sum(float(r[3]) for r in part)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "ASTMG173.csv")
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return bands(path)


def main(args):
    global VISIBLE
    if len(args) not in (1, 2) or (len(args) == 2 and args[0] != "--write"):
        print(__doc__)
        return 2
    sun = load("sunlight.csv") if args == ["--check"] else fetch(args[-1])
    VISIBLE = visible(sun)
    made = {"sunlight.csv": sun, "values.csv": values(), "house-plants.csv": PLANTS, "account.csv": account()}
    for name, rows in made.items():
        if args[0] == "--write":
            with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
                csv.writer(f, lineterminator="\n").writerows(rows)
        if load(name) != cells(rows):
            fault(f"extract/{name} is not what the program makes")
    total = sum(float(r[2]) for r in sun[1:])
    part = sum(float(r[2]) for r in sun[1:] if float(r[0]) >= 400 and float(r[1]) <= 700)
    if abs(total - 1000) > 3:
        fault("the sunlight does not add up to 1000 W")
    print(f"sunlight {total:.0f} W, visible {part:.0f} W, {VISIBLE:.1f} kJ for a mole of visible photons")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
