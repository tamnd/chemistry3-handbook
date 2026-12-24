"""Fetch the source of the data set mercury-1951 and check the numbers.

T. B. Douglas, A. F. Ball and D. C. Ginnings, "Heat Capacity of Liquid Mercury Between 0 and 450 C; Calculation of
Certain Thermodynamic Properties of the Saturated Liquid and Vapor", Journal of Research of the National Bureau of
Standards 46, 334-348 (1951), doi:10.6028/jres.046.038.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The tables are typed from the image of page 342. The scan is there for a person who wants to compare. Date of the first
download: 2026-12-24.

The checks:
  * the two typings are the same;
  * vapour less liquid is the heat of vaporization within 0.11 cal/mol in each row of Table 3. The row at 420 C fails by
    900 cal/mol: a printing error of the paper;
  * the heat capacities, added up between two rows, give the steps of the enthalpy and of the entropy of the liquid;
  * the entropy of the vapour is that of an ideal gas of atoms, up to 0.022 cal/(mol K) for the real gas at 500 C;
  * the slope of equation 19 at 760 mmHg is the printed 13.6808 mmHg per degree;
  * the two roads to the liquid at -38.88 C of Chapter 4.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "jresv46n4p334_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/46/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("table-3.csv", "table-4.csv", "table-5.csv", "numbers.csv")
CALORIE = 4.184                                    # J
ZERO = 273.15
H, K, U = 6.62607015e-34, 1.380649e-23, 1.66053906892e-27
MASS = 200.59                                      # u, mercury
faults = []


def near(what, got, want, tol, quiet=True):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")
    elif not quiet:
        print(f"{what}: {got:.6g}")


def read(folder, name):
    with open(os.path.join(HERE, folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def table(number):
    return [{k: float(v) for k, v in r.items()} for r in read("extract", f"table-{number}.csv")]


def gas(t_c, mmhg):
    """The entropy of an ideal gas of mercury atoms in cal/(mol K)."""
    T, p = t_c + ZERO, mmhg * 101325 / 760
    wave = H / math.sqrt(2 * math.pi * MASS * U * K * T)
    return 1.98719 * (math.log(K * T / (p * wave ** 3)) + 2.5)


def check():
    for name in FILES:
        if read("extract", name) != read("typed-again", name):
            faults.append("typing")
            print(f"fault: the two typings of {name} are not the same")
    n = {r["name"]: float(r["value"]) for r in read("extract", "numbers.csv")}
    heat, cap, ent = table(3), table(4), table(5)
    for t in (heat, cap, ent):
        near("the number of rows", len(t), 30, 0)
    for a, b in zip(heat, ent):
        at = f" at {a['t_C']:g} C"
        printing = 900.0 if a["t_C"] == 420 else 0.0
        near("vapour less liquid" + at, a["H_vapour"] - a["H_liquid"], a["H_vaporization"] - printing, 0.11)
        jump = (a["H_vapour"] - a["H_liquid"]) / (a["t_C"] + ZERO)
        near("the entropy of vaporization" + at, b["S_vapour"] - b["S_liquid"], jump, 0.010)
        near("the entropy of the vapour" + at, b["S_vapour"], gas(b["t_C"], b["p_mmHg"]), 0.022)
    for i in range(29):
        at = f" from {cap[i]['t_C']:g} C"
        a, b = cap[i]["t_C"] + ZERO, cap[i + 1]["t_C"] + ZERO
        mean = (cap[i]["Cs_liquid"] + cap[i + 1]["Cs_liquid"]) / 2
        near("the step of the entropy" + at, ent[i + 1]["S_liquid"] - ent[i]["S_liquid"], mean * math.log(b / a), 5e-4)
        if b < 640:
            near("the step of the enthalpy" + at, heat[i + 1]["H_liquid"] - heat[i]["H_liquid"], mean * (b - a), 0.15)
        near("C_p less C_s" + at, cap[i]["Cp_liquid"] - cap[i]["Cs_liquid"], 0.003, 0.0031)
    near("the slope of equation 19", 1 / n["eq19_a1"], n["slope_at_boiling_point"], 1e-4)
    first, boil = ent[0], next(r for r in ent if r["t_C"] == 356.58)
    top = gas(boil["t_C"], boil["p_mmHg"]) * CALORIE
    jump = (boil["S_vapour"] - boil["S_liquid"]) * CALORIE
    cooling = (boil["S_liquid"] - first["S_liquid"]) * CALORIE
    up = (n["entropy_solid_at_melting_point"] + n["entropy_of_melting"]) * CALORIE
    near("the gas in J/(mol K)", top, 190.40, 0.02, False)
    near("the jump", jump, 94.10, 0.01, False)
    near("the cooling", cooling, 27.24, 0.01, False)
    near("the road down", top - jump - cooling, 69.06, 0.02, False)
    near("the road up", up, 69.96, 0.01, False)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            faults.append("sum")
            print("fault: the scan is not the file that was read for this data set; compare the tables by eye")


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
