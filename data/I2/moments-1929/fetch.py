#!/usr/bin/env python3
"""Magnetic susceptibilities of salts from the International Critical Tables, 1929: get the page images and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download these images to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "https://archive.org/download/international-critical-tables_1929_6/page/n{}_w1800.jpg"
SCAN = 15                                      # the image of page p has the number p + 15
WATER, ZINC, MAGNESIUM, POTASSIUM, CHLORIDE, ALUM, LANTHANUM, IRON = 18.015, 287.54, 246.47, 174.25, 74.55, 474.37, 565.98, 422.39
ODD = {("NiSO4.7H2O", "-195.81"), ("NiSO4.7H2O", "-103.5"), ("Gd(C2H5SO4)3.9H2O", "-253")}      # the rows that do not fit

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the page images."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def moment(chi, grams, shells, celsius):
    """The moment in Bohr magnetons; chi for one gram and shells for one mole, both in 1e-6 cm^3 of the cgs units."""
    return 2.828 * math.sqrt((chi * grams - shells) * 1e-6 * (celsius + 273.15))


def check():
    rows, again = table("extract", "susceptibility"), table("typed-again", "susceptibility")
    if len(rows) != len(again):
        fault(f"{len(rows)} rows and {len(again)} rows")
    names = table("extract", "formulas")
    if [int(n["row"]) for n in names] != list(range(1, len(rows) + 1)):
        fault("formulas.csv does not have one name for each row")
    for row, name in zip(rows, names):
        row["formula_in_the_table"] = name["formula_in_the_table"]
    for a, b in zip(rows, again):
        for column, value in b.items():
            if a[column] != value:
                fault(f"{a['formula_in_the_table']}: {column} is '{a[column]}' and '{value}'")
    print(f"susceptibility: {len(rows)} rows, typed two times")
    one = {r["formula_in_the_table"]: float(r["chi"]) for r in rows if float(r["chi"]) < 0}
    water, zinc = WATER * one["H2O"], ZINC * one["ZnSO4.7H2O"]
    shells = {"ZnSO4.7H2O": zinc, "ZnSO4.7H2O - H2O + K2SO4": zinc - water + POTASSIUM * one["K2SO4"], "ZnSO4.7H2O - 2 H2O": zinc - 2 * water,
              "K2SO4.Al2(SO4)3.24H2O / 2": ALUM * one["K2SO4.Al2(SO4)3.24H2O"],
              "K4Fe(CN)6.3H2O - 3 H2O - KCl / 2": IRON * one["K4Fe(CN)6.3H2O"] - 3 * water - CHLORIDE * one["KCl"] / 2,
              "La2(SO4)3 / 2 + 4 H2O": LANTHANUM * one["La2(SO4)3"] / 2 + 4 * water}
    if abs(MAGNESIUM * one["MgSO4.7H2O"] - zinc) > 3:
        fault("the salts of magnesium and zinc do not agree")
    for salt in table("extract", "salts"):
        if salt["from"] in shells and abs(shells[salt["from"]] - float(salt["shells"])) > 1.2:
            fault(f"{salt['formula']}: the closed shells give {shells[salt['from']]:.0f}")
        out = []
        for r in rows:
            if r["formula_in_the_table"] == salt["formula_in_the_table"] and r["celsius"]:
                m = moment(float(r["chi"]), float(salt["grams"]), float(salt["shells"]), float(r["celsius"]))
                out.append(f"{m:.2f}")
                off = m / math.sqrt(int(salt["single"]) * (int(salt["single"]) + 2))
                odd = (r["formula_in_the_table"], r["celsius"]) in ODD
                if odd != (off < 0.9 or r["formula_in_the_table"] == "NiSO4.7H2O" and off > 1.2):
                    fault(f"{salt['formula']} at {r['celsius']}: {m:.2f} is not where we saw it")
        print(f"{salt['formula']}: moments {' '.join(out) or 'none, no temperature'}")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = sums()
    pages = sorted({int(r["page"]) for r in table("extract", "susceptibility")})
    for page in pages:
        path = os.path.join(out, f"p{page}.jpg")
        if not os.path.exists(path):
            request = urllib.request.Request(IMAGE.format(page + SCAN), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        if sha256(path) != want[f"p{page}.jpg"]:
            fault(f"p{page}.jpg is not the image of 2026-12-24; compare the numbers by eye")
    print(f"{len(pages)} page images in {out}")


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
