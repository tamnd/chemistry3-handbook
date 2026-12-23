#!/usr/bin/env python3
"""Pressures of helium, nitrogen and carbon dioxide in a closed bulb at three temperatures, the volumes of toluene and water, and the
vapour of cold nitrogen, from the NIST Chemistry WebBook.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the pages into FOLDER, and compare them with extract/ as well
  python fetch.py --write FOLDER   the same, and write extract/ from the pages

It also makes extract/gauge-simulated.csv: nitrogen as a real gauge could show it. Each reading is the pressure of the table plus a
random error with a standard deviation of 0.0002 bar, rounded to 0.0001 bar. The seed is fixed, so each run gives the same file.
"""

import csv
import os
import random
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/fluid.cgi"
ASK = {"Action": "Data", "Wide": "on", "Digits": "7", "RefState": "DEF", "PUnit": "bar", "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s",
       "STUnit": "N/m"}
GASES = [("helium", "C7440597"), ("nitrogen", "C7727379"), ("carbon dioxide", "C124389")]
DENSITIES = ["0.01", "0.02", "0.03", "0.04"]
TRIPLE, BATH, TIN = 273.16, 373.124, 505.078       # the last one is where tin freezes on the scale of 1990
LIQUIDS = [("toluene", "C108883", {"TLow": "0", "THigh": "100", "TInc": "10"}),
           ("water", "C7732185", {"TLow": "0.01", "THigh": "99.97", "TInc": "9.996"})]
COLD = {"ID": "C7727379", "Type": "SatP", "TLow": "63.151", "THigh": "77.151", "TInc": "1", "TUnit": "K", "DUnit": "mol/l"}
SEED, SPREAD = 1848, 0.0002
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line(points):
    """The line of least squares: the value at zero and the slope."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return my - slope * mx, slope


def gauge():
    rng, out = random.Random(SEED), [["density_mol_L", "p_273_bar", "p_505_bar"]]
    for r in read("pressures.csv"):
        if r["gas"] == "nitrogen":
            out.append([r["density_mol_L"]] + [f"{float(r[k]) + rng.gauss(0, SPREAD):.4f}" for k in ("p_273_bar", "p_505_bar")])
    return out


def compare(name, new, write):
    path = os.path.join(HERE, "extract", name)
    if write:
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(new)
    with open(path, newline="", encoding="utf-8") as f:
        if list(csv.reader(f)) != new:
            fault(f"{name} is not what the program makes")


def check():
    rows, ends = read("pressures.csv"), []
    if [(r["gas"], r["density_mol_L"]) for r in rows] != [(g, d) for g, _ in GASES for d in DENSITIES]:
        fault("the rows are not three gases at four densities")
    for gas, _ in GASES:
        points = [(float(r["density_mol_L"]), float(r["p_373_bar"]) / float(r["p_273_bar"])) for r in rows if r["gas"] == gas]
        end, slope = line(points)
        ends.append(end)
        print(f"{gas}: " + ", ".join(f"{q:.5f}" for _, q in points) + f"; the line starts at {end:.5f}, slope {slope:+.4f} L/mol, "
              f"so T = {end * TRIPLE:.3f} K")
        tin, slope = line([(float(r["density_mol_L"]), float(r["p_505_bar"]) / float(r["p_273_bar"])) for r in rows if r["gas"] == gas])
        print(f"  the third bath: the line starts at {tin:.5f}, slope {slope:+.4f} L/mol, so T = {tin * TRIPLE:.3f} K")
        if abs(tin * TRIPLE - TIN) > 0.02:
            fault(f"{gas} does not find the temperature of the third bath")
    if max(ends) - min(ends) > 0.0001 or abs(sum(ends) / 3 * TRIPLE - BATH) > 0.01:
        fault("the three lines do not meet at the temperature of the page")
    for name in ("toluene", "water"):
        table = [(float(r["t_C"]), float(r["volume_cm3_g"])) for r in read("liquids.csv") if r["liquid"] == name]
        a, b = table[0], table[-1]
        half = min(table, key=lambda r: abs(r[0] - 50))
        print(f"{name}: {len(table)} volumes; at {half[0]} °C it has done {100 * (half[1] - a[1]) / (b[1] - a[1]):.1f} % of its way")
        if len(table) != 11:
            fault(f"{name} has {len(table)} rows")
    cold = [(float(r["T_K"]), float(r["p_bar"]), float(r["vapour_mol_L"])) for r in read("nitrogen-cold.csv")]
    a, b = next((a, b) for a, b in zip(cold, cold[1:]) if a[2] <= 0.04 < b[2])
    part = (0.04 - a[2]) / (b[2] - a[2])
    print(f"nitrogen at 0.04 mol/L begins to condense at {a[0] + part * (b[0] - a[0]):.1f} K and {a[1] + part * (b[1] - a[1]):.3f} bar")
    if len(cold) != 15:
        fault(f"cold nitrogen has {len(cold)} rows")


def page(out, name, ask):
    path = os.path.join(out, name)
    if not os.path.exists(path):
        request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK | ask), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(6)        # the robots file of the site asks for five seconds
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    pressures = [["gas", "density_mol_L", "p_273_bar", "p_373_bar", "p_505_bar"]]
    for gas, code in GASES:
        for d in DENSITIES:
            row = [gas, d]
            for t in (TRIPLE, BATH, TIN):
                first = page(out, f"{gas.replace(' ', '-')}-{d}-{t}.tsv", {"ID": code, "Type": "IsoChor", "D": d, "TLow": str(t), "THigh": str(t + 1),
                                                                         "TInc": "1", "TUnit": "K", "DUnit": "mol/l"})[0]
                if abs(float(first["Temperature (K)"]) - t) > 0.0006:
                    fault(f"{gas} at {d} mol/L has {first['Temperature (K)']} K and not {t} K")
                row.append(first["Pressure (bar)"])
            pressures.append(row)
    liquids = [["liquid", "t_C", "volume_cm3_g"]]
    for name, code, ask in LIQUIDS:
        for r in page(out, f"{name}.tsv", ask | {"ID": code, "Type": "IsoBar", "P": "1.01325", "TUnit": "C", "DUnit": "g/ml"}):
            volume = r.get("Volume (l, ml/g)") or r["Volume (ml/g)"]
            liquids.append([name, r["Temperature (C)"], volume])
    cold = [["T_K", "p_bar", "vapour_mol_L"]]
    for r in page(out, "nitrogen-cold.tsv", COLD):
        cold.append([r["Temperature (K)"], r["Pressure (bar)"], r["Density (v, mol/l)"]])
    for name, new in (("pressures.csv", pressures), ("liquids.csv", liquids), ("nitrogen-cold.csv", cold)):
        compare(name, new, write)


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    compare("gauge-simulated.csv", gauge(), write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
