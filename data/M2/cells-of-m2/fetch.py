#!/usr/bin/env python3
"""Cells, contents and densities of the solids of M2, computed from records of the Crystallography Open Database.

usage:
  python3 -I fetch.py DIR           download the records to DIR (or use those that are there), compute, compare with extract/
  python3 -I fetch.py --write DIR   the same, and write extract/cells.csv
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

The program reads the edges, the slanted angle, the formula and the number of formula units of each record. The density is
computed here from the cell and the molar mass and is compared with the density that the record prints. It waits 4 seconds
between two files. The file extract/measured.csv was typed by hand from the pages that it names.
"""

import csv
import io
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
N_A = 6.02214076e23
# record, name of the solid
RECORDS = [("9003308", "sodium chloride"), ("9003112", "potassium chloride"), ("9008789", "caesium chloride"), ("2300449", "fluorite"),
           ("9000107", "sphalerite"), ("9004141", "rutile"), ("5000216", "copper"), ("9008459", "silver"), ("9008463", "gold"),
           ("9011998", "silicon"), ("9011997", "diamond"), ("9007457", "sodium fluoride"), ("1011282", "sodium fluoride"),
           ("9007497", "copper(I) oxide"), ("9008597", "silver chloride"), ("5000115", "pyrite"), ("9000926", "magnetite"),
           ("9008694", "galena"), ("3500015", "sucrose")]
# the standard atomic weights in the short form of IUPAC, g/mol
MASS = {"H": 1.008, "C": 12.011, "O": 15.999, "F": 18.998, "Na": 22.990, "S": 32.06, "Cl": 35.45, "K": 39.098, "Ca": 40.078,
        "Ti": 47.867, "Fe": 55.845, "Cu": 63.546, "Zn": 65.38, "Ag": 107.87, "Cs": 132.91, "Au": 196.97, "Pb": 207.2, "Si": 28.085}
HEAD = ["record", "solid", "formula", "zf", "a_pm", "b_pm", "c_pm", "beta_deg", "volume_nm3", "molar_mass", "density"]
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def field(text, name):
    m = re.search(rf"^_{name}\s+(\S.*)$", text, re.M)
    return m.group(1).strip().strip("'\"") if m else None


def places(text):
    """'7.789(8)' has three places after the point."""
    v = re.sub(r"\(\d+\)", "", text)
    return float(v), len(v.partition(".")[2])


def edge(text, name):
    """The edge in pm, with as many figures as the record has."""
    v, n = places(field(text, name))
    return f"{100 * v:.{max(n - 2, 0)}f}"


def molar_mass(formula):
    return sum(MASS[e] * float(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)([\d.]*)", formula))


def density(row):
    v = float(row["a_pm"]) * float(row["b_pm"]) * float(row["c_pm"]) * math.sin(math.radians(float(row["beta_deg"]))) * 1e-30
    return int(row["zf"]) * molar_mass(row["formula"]) / (N_A * v)


def compute(folder):
    out = []
    for record, solid in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            text = f.read()
        if any(places(field(text, f"cell_angle_{k}"))[0] != 90 for k in ("alpha", "gamma")):
            fault(f"{record}: an angle besides beta is not 90 degrees")
        row = {"record": record, "solid": solid, "formula": field(text, "chemical_formula_sum").replace(" ", ""),
               "zf": field(text, "cell_formula_units_Z"), "a_pm": edge(text, "cell_length_a"), "b_pm": edge(text, "cell_length_b"),
               "c_pm": edge(text, "cell_length_c"), "beta_deg": f"{places(field(text, 'cell_angle_beta'))[0]:g}"}
        v = float(row["a_pm"]) * float(row["b_pm"]) * float(row["c_pm"]) * math.sin(math.radians(float(row["beta_deg"])))
        row["volume_nm3"] = f"{v * 1e-9:.5f}"
        row["molar_mass"] = f"{molar_mass(row['formula']):.3f}"
        row["density"] = f"{density(row):.3f}"
        printed = field(text, "exptl_crystal_density_diffrn")
        if printed and abs(float(printed.split("(")[0]) / float(row["density"]) - 1) > 0.002:
            fault(f"{record}: the record prints the density {printed}, and the cell gives {row['density']}")
        out.append(row)
    return out


def check():
    with open(os.path.join(HERE, "extract", "cells.csv"), encoding="utf-8") as f:
        cells = list(csv.DictReader(f))
    with open(os.path.join(HERE, "extract", "measured.csv"), encoding="utf-8") as f:
        measured = list(csv.DictReader(f))
    if [r["record"] for r in cells] != [r for r, _ in RECORDS]:
        fault("the records of extract/cells.csv are not those of the program")
    for r in cells:
        if abs(density(r) - float(r["density"])) > 0.0006:
            fault(f"{r['record']}: the density is not the one of the cell")
    by = {r["record"]: r for r in cells}
    far = []
    for m in measured:
        d = float(by[m["record"]]["density"]) / float(m["density"]) - 1
        print(f"  {m['solid']:16s} {m['record']}  cell {by[m['record']]['density']:>7s}  measured {m['density']:>6s}  {100 * d:+.1f} %")
        if m["lab"] == "yes" and abs(d) > 0.01:
            far.append(m["record"])
    if sum(m["lab"] == "yes" for m in measured) != 10 or far != ["9008597"]:
        fault("the lab needs ten solids, and only silver chloride is more than one percent off")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--check" not in sys.argv:
        if len(args) != 1:
            sys.exit(__doc__)
        os.makedirs(args[0], exist_ok=True)
        for record, _ in RECORDS:
            path = os.path.join(args[0], record + ".cif")
            if not os.path.exists(path):
                ask = urllib.request.Request(f"https://www.crystallography.net/cod/{record}.cif", headers={"User-Agent": "generic-reader/1.0"})
                with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                    f.write(r.read())
                time.sleep(4)
        out = io.StringIO()
        w = csv.DictWriter(out, HEAD, lineterminator="\n")
        w.writeheader()
        w.writerows(compute(args[0]))
        path = os.path.join(HERE, "extract", "cells.csv")
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out.getvalue())
        elif open(path, encoding="utf-8").read() != out.getvalue():
            fault("extract/cells.csv is not what the records give")
    check()
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
