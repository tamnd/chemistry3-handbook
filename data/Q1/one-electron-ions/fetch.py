#!/usr/bin/env python3
"""Atoms with one electron left: check the wavelengths of the step from level 2 to level 1.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py             say where to read the numbers, and check them

The tables of the database are not copied, so nothing is downloaded. To compare a row, open the form for lines and ask for
the spectrum of the ion, for example "Ar XVIII", in vacuum wavelengths.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORM = "https://physics.nist.gov/PhysRefData/ASD/lines_form.html"
HC = 1239.8419843                # eV nm, from the exact values of h, c and e
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line(points):
    """The straight line of least squares: the value at zero and the slope."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return my - slope * mx, slope


def check():
    rows, theory = table("lines.csv"), {r["symbol"]: r for r in table("theory.csv")}
    if (len(rows), len(theory)) != (9, 11):
        fault(f"rows: {len(rows)} and {len(theory)}, and there should be 9 and 11")
    points = {int(r["Z"]): (int(r["Z"]) ** 2, HC / float(r["wave_nm"]) / int(r["Z"]) ** 2) for r in rows}
    zero, slope = line([points[int(r["Z"])] for r in rows if r["use"] == "fit"])
    print(f"E/Z^2 = {zero:.4f} + {slope:.3e} Z^2, without sulfur")
    if abs(zero - 10.2013) > 1e-4 or abs(slope - 1.682e-4) > 2e-7:
        fault("the line is not the one of the chapter")
    sulfur = next(r for r in rows if r["symbol"] == "S")
    told = HC / 256 / (zero + slope * 256)
    if abs(told - float(sulfur["wave_nm"])) > float(sulfur["uncertainty_nm"]):
        fault(f"sulfur: the line gives {told:.5f} nm")
    for r in rows:
        if r["symbol"] in theory:
            want = HC / float(theory[r["symbol"]]["step_eV"])
            if abs(want / float(r["wave_nm"]) - 1) > 2e-4:
                fault(f"{r['symbol']}: measured {r['wave_nm']}, calculated {want:.6f} nm")
    last = 0.0
    for r in sorted(theory.values(), key=lambda r: int(r["Z"])):
        ratio = float(r["step_eV"]) / int(r["Z"]) ** 2
        if ratio <= last:
            fault(f"{r['symbol']}: the ratio does not rise")
        last = ratio
    print(f"{len(rows)} measured wavelengths, {len(theory)} calculated energies; {len(faults)} faults")


if __name__ == "__main__":
    if "--check" not in sys.argv[1:]:
        print("The numbers can be read at " + FORM)
    check()
    sys.exit(1 if faults else 0)
