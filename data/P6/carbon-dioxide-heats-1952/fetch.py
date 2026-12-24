"""Fetch the source of the data set carbon-dioxide-heats-1952 and check the numbers.

J. F. Masi and B. Petkof, "Heat Capacity of Gaseous Carbon Dioxide", Journal of Research of the National Bureau of
Standards 48, 179-187 (1952), Research Paper 2303, doi:10.6028/jres.048.025.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Table 3 is typed from the image of page 186. The scan is there for a person who wants to compare. Date of the first
download: 2026-12-24.

The checks:
  * the two typings are the same;
  * a straight line through the three pressures of carbon dioxide gives the printed value at zero pressure and the printed
    slope;
  * for oxygen the value at 1 atm less the part of the pressure is the printed value;
  * the heats of four motions of the CO2 molecule, computed from its wave numbers, are within 0.0025 R of the printed values.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "jresv48n3p179_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/048/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
KELVIN = 1.438777                                  # K for one wave number
CO2 = (667, 667, 1333, 2349)                       # wave numbers of the four motions, from the CCCBDB of NIST
O2 = (1556.23,)                                    # the first step of O2, from the NIST Chemistry WebBook
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def read(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def shaking(waves, t):
    """The heat capacity of ladders with equal steps, in R."""
    return sum(x * x * math.exp(x) / (math.exp(x) - 1) ** 2 for x in (KELVIN * w / t for w in waves))


def check():
    for name in ("oxygen", "carbon-dioxide"):
        if read("extract", name) != read("typed-again", name):
            faults.append("typing")
            print(f"fault: the two typings of {name} are not the same")
    for r in read("extract", "oxygen"):
        at, t = f"oxygen at {r['t_C']:g} C", r["t_C"] + 273.15
        near(at + ", less the part of the pressure", r["cp_1atm"] - r["pressure_part"], r["cp0_observed"], 0.00006)
        hand = 3.5 + shaking(O2, t)
        near(at + ", by hand", hand, r["cp0_observed"], 0.0045)
        print(f"{at}: measured {r['cp0_observed']:.4f} R, by hand {hand:.4f} R")
    for r in read("extract", "carbon-dioxide"):
        at, t = f"carbon dioxide at {r['t_C']:g} C", r["t_C"] + 273.15
        heats = (r["cp_0p5atm"], r["cp_1atm"], r["cp_1p5atm"])
        slope = heats[2] - heats[0]
        near(at + ", slope", slope, r["slope_per_atm"], 0.0004)
        near(at + ", at zero pressure", sum(heats) / 3 - slope, r["cp0_observed"], 0.0006)
        hand = 3.5 + shaking(CO2, t)
        near(at + ", by hand", hand, r["cp0_observed"], 0.0025)
        print(f"{at}: measured {r['cp0_observed']:.3f} R, by hand {hand:.4f} R")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            faults.append("sum")
            print("fault: the scan is not the file that was read for this data set; compare the table by eye")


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
