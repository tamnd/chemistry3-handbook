#!/usr/bin/env python3
"""The lines of water and of three other substances: get the tables and check the numbers.

usage:
  python3 -I fetch.py DIR       download the tables of the WebBook to DIR, compare checksums and rows, then check the numbers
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
R = 8.314462618
URL = (
    "https://webbook.nist.gov/cgi/fluid.cgi?Action=Data&Wide=on&Type=SatP&Digits=5&RefState=DEF&TUnit=K&PUnit=bar&DUnit=mol%2Fl"
    "&HUnit=kJ%2Fmol&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm&ID={}&TLow={}&THigh={}&TInc={}"
)
RUNS = {
    "water-0.txt": ("C7732185", "273.16", "283.16", "10"),
    "water-1.txt": ("C7732185", "283.15", "453.15", "10"),
    "water-2.txt": ("C7732185", "475", "645", "10"),
    "carbon-dioxide.txt": ("C124389", "216.6", "304", "8"),
    "ammonia.txt": ("C7664417", "196", "404", "16"),
    "propane.txt": ("C74986", "190", "366", "16"),
}
FILES = {"water": ("water-0.txt", "water-1.txt", "water-2.txt"), "carbon-dioxide": ("carbon-dioxide.txt",), "ammonia": ("ammonia.txt",), "propane": ("propane.txt",)}
COLUMNS = {
    "T_K": "Temperature (K)", "p_bar": "Pressure (bar)", "V_liquid_L_per_mol": "Volume (l, l/mol)", "V_vapour_L_per_mol": "Volume (v, l/mol)",
    "H_liquid_kJ_per_mol": "Enthalpy (l, kJ/mol)", "H_vapour_kJ_per_mol": "Enthalpy (v, kJ/mol)",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the sources."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.6g} here and {printed} in the source")


def melting_pressure(T):
    """The pressure in Pa at which ice melts at T, equation (1) of IAPWS R14-08."""
    c = {r["symbol"]: float(r["value"]) for r in table("ice-line-coefficients") if r["equation"] == "melting"}
    return c["p"] * (1 + sum(c[f"a{i}"] * (1 - (T / c["T"]) ** c[f"b{i}"]) for i in (1, 2, 3)))


def dense_ice_pressure(equation, T):
    """The pressure in Pa at which ice III, V or VI melts at T, equations (2) to (4) of IAPWS R14-08."""
    c = {r["symbol"]: float(r["value"]) for r in table("ice-line-coefficients") if r["equation"] == equation}
    return 1e6 * c["p_MPa"] * (1 - c["a"] * (1 - (T / c["T"]) ** c["b"]))


def sublimation_pressure(T):
    """The pressure in Pa of the vapour of ice at T, equation (6) of IAPWS R14-08."""
    c = {r["symbol"]: float(r["value"]) for r in table("ice-line-coefficients") if r["equation"] == "sublimation"}
    x = T / c["T"]
    return c["p"] * math.exp(sum(c[f"a{i}"] * x ** c[f"b{i}"] for i in (1, 2, 3)) / x)


def check():
    lines = {}
    for r in table("lines"):
        lines.setdefault(r["substance"], []).append({k: float(r[k]) for k in COLUMNS})
    for name, rows in lines.items():
        print(name, len(rows), "rows")
        # the equation of Clapeyron joins the columns: slope of ln p from three rows against the heat and the two volumes
        for a, b, c in zip(rows, rows[1:], rows[2:]):
            if max(b["T_K"] - a["T_K"], c["T_K"] - b["T_K"]) > 16.1 or c["p_bar"] > 0.7 * rows[-1]["p_bar"]:
                continue
            x = [1 / r["T_K"] for r in (a, b, c)]
            y = [math.log(r["p_bar"]) for r in (a, b, c)]
            slope = y[0] * (x[1] - x[2]) / ((x[0] - x[1]) * (x[0] - x[2])) + y[1] * (2 * x[1] - x[0] - x[2]) / ((x[1] - x[0]) * (x[1] - x[2])) + y[2] * (x[1] - x[0]) / ((x[2] - x[0]) * (x[2] - x[1]))
            grows = b["p_bar"] * 1e5 * (b["V_vapour_L_per_mol"] - b["V_liquid_L_per_mol"]) * 1e-3
            heat = b["H_vapour_kJ_per_mol"] - b["H_liquid_kJ_per_mol"]
            near(f"{name} at {b['T_K']:g} K, heat from the slope", -slope * grows / b["T_K"] / 1000, heat, 0.012 * heat)
    for r in table("check-values"):
        T = float(r["T_K"])
        got = {"melting": melting_pressure, "sublimation": sublimation_pressure}.get(r["equation"], lambda T, name=r["equation"]: dense_ice_pressure(name, T))(T) / 1e6
        near(f"{r['equation']} at {r['T_K']} K", got, float(r["p_MPa"]), 0.6 * 10 ** (math.floor(math.log10(float(r["p_MPa"]))) - 5))
    near("two lines meet", sublimation_pressure(273.16), 611.657, 0.001)
    for r in table("formulas"):
        T = float(r["checked_T_K"])
        p = 10 ** (float(r["A"]) - float(r["B"]) / (T + float(r["C"])))
        if not 0.99 < p < 1.03:
            fault(f"{r['substance']}, {r['phase']}: {p:.4f} bar at {T} K")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want, source = sums(), {}
    for name, run in RUNS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(*run), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(5)
        if name in want and sha256(path) != want[name]:
            fault(f"{name} is not the file that was read for this data set")
        with open(path, encoding="utf-8") as f:
            source[name] = list(csv.DictReader(f, delimiter="\t"))
    kept = {name: {float(r["Temperature (K)"]): r for n in names for r in source[n] if r["Temperature (K)"] != "283.16"} for name, names in FILES.items()}
    if "--write" in sys.argv:
        with open(os.path.join(HERE, "extract", "lines.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["substance", *COLUMNS])
            for name, rows in kept.items():
                w.writerows([name, *(rows[T][c] for c in COLUMNS.values())] for T in sorted(rows))
    for r in table("lines"):
        for k, c in COLUMNS.items():
            if float(kept[r["substance"]][float(r["T_K"])][c]) != float(r[k]):
                fault(f"{r['substance']} at {r['T_K']} K: {k}")


def main(args):
    if not args:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
