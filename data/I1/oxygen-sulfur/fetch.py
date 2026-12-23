"""Fetch the sources of the data set oxygen-sulfur, build the numbers of the chapter "Oxygen and Sulfur" and check them.

Heats, Gibbs energies and entropies: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical
Thermodynamic Properties", National Bureau of Standards Technical Note 270-3 (1968).
Liquid sulfur: E. Theilig, "A Primer on Sulfur for the Planetary Geologist", NASA Contractor Report 3594 (1982), Table 4 for
the viscosity (after Bacon and Fanelli, 1943) and Table 2 for the chains (after MacKnight and Tobolsky, 1965).

usage:
  python3 -I fetch.py DIR      download the two reports to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"nbstechnicalnote270-3.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf",
         "nasa-cr-3594.pdf": "https://ntrs.nasa.gov/api/citations/19820025583/downloads/19820025583.pdf"}
CAL = 4.184                                             # J, the calorie of the source
R = 8.314                                               # J/(K mol)
FLOOR = 432.0                                           # K, where the liquid begins to be stiff

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def column(name):
    """One column of heats.csv in kJ/mol (or J/(K mol) for S_cal), by species."""
    return {row["species"]: float(row[name]) * CAL for row in read("heats.csv") if row[name]}


def bonds():
    """Mean energies of bonds, kJ/mol."""
    h = column("dfH_kcal")
    oh = (2 * h["H(g)"] + h["O(g)"] - h["H2O(g)"]) / 2
    return {"O=O": 2 * h["O(g)"], "O-H": oh, "O-O": 2 * h["O(g)"] + 2 * h["H(g)"] - h["H2O2(g)"] - 2 * oh,
            "S=S": 2 * h["S(g)"] - h["S2(g)"], "Se=Se": 2 * h["Se(g)"] - h["Se2(g)"],
            "Te=Te": 2 * h["Te(g)"] - h["Te2(g)"], "S-S": h["S(g)"] - h["S8(g)"] / 8,
            "S-F in SF6": (h["S(g)"] + 6 * h["F(g)"] - h["SF6(g)"]) / 6,
            "S-F in SF4": (h["S(g)"] + 4 * h["F(g)"] - h["SF4(g)"]) / 4}


def ring_heat():
    """The heat of taking one more ring into a chain, kJ/mol, read out of two rows of the table of chains.

    Below the floor nearly all sulfur is in rings, and the mean chain of n rings has n = 1/(1 - q), so q = 1 - 1/n.
    """
    n = {int(row["T_K"]): float(row["mean_S8_in_a_chain"]) for row in read("chains.csv")}
    return R * math.log((1 - 1 / n[428]) / (1 - 1 / n[400])) / (1 / 400 - 1 / 428) / 1000


def chain_fraction(kelvin, heat=16.0, floor=FLOOR):
    """The share of sulfur in chains above the floor, in the model of the chapter."""
    return 1 - math.exp(heat * 1000 / R * (1 / kelvin - 1 / floor)) if kelvin > floor else 0.0


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    h, g = column("dfH_kcal"), column("dfG_kcal")
    out = bonds()
    out["O8, eight single bonds"] = 8 * out["O-O"]
    out["four O2"] = 4 * out["O=O"]
    out["S8, eight single bonds"] = 8 * out["S-S"]
    out["four S2"] = 4 * out["S=S"]
    for n in (2, 6, 7, 8):
        out[f"an atom in S{n}, over the crystal"] = h[f"S{n}(g)"] / n
    out["peroxide falls apart, G"] = g["H2O(liq)"] - g["H2O2(aq)"]
    out["peroxide falls apart, H"] = h["H2O(liq)"] - h["H2O2(aq)"]
    out["two gases, H"] = 2 * h["H2O(g)"] - 2 * h["H2S(g)"] - h["SO2(g)"]
    out["two gases, G"] = 2 * g["H2O(g)"] - 2 * g["H2S(g)"] - g["SO2(g)"]
    out["S to SO2"] = h["SO2(g)"]
    out["SO2 to SO3"] = h["SO3(g)"] - h["SO2(g)"]
    out["SO3 to acid"] = h["H2SO4(liq)"] - h["SO3(g)"] - h["H2O(liq)"]
    out["acid to thin acid"] = h["H2SO4(aq)"] - h["H2SO4(liq)"]
    for n in (1, 2, 4):
        out[f"acid with {n} H2O"] = h[f"H2SO4(in {n} H2O)"] - h["H2SO4(liq)"]
    out["one more ring"] = ring_heat()
    for kelvin in (460, 473, 500, 600):
        out[f"chains at {kelvin} K, percent"] = 100 * chain_fraction(kelvin)
    return out


PRINTED = {"O=O": 498, "O-H": 463, "O-O": 144, "S=S": 429, "S-S": 266, "Se=Se": 308, "Te=Te": 225,
           "an atom in S2, over the crystal": 64.2,
           "an atom in S6, over the crystal": 17.1, "an atom in S7, over the crystal": 16.2, "an atom in S8, over the crystal": 12.8,
           "S-F in SF6": 327, "S-F in SF4": 342,
           "O8, eight single bonds": 1149, "four O2": 1993, "S8, eight single bonds": 2128, "four S2": 1717,
           "peroxide falls apart, G": -103, "peroxide falls apart, H": -94.7, "two gases, H": -146, "two gases, G": -89.9,
           "S to SO2": -296.8, "SO2 to SO3": -98.9, "SO3 to acid": -132.4, "acid to thin acid": -95.3,
           "acid with 1 H2O": -27.8, "acid with 2 H2O": -41.5, "acid with 4 H2O": -53.9, "one more ring": 16.0,
           "chains at 460 K, percent": 24, "chains at 473 K, percent": 32, "chains at 500 K, percent": 45,
           "chains at 600 K, percent": 71}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:32} {value:10.3f}")
        digits = len(str(PRINTED[name]).partition(".")[2])
        if abs(value - PRINTED[name]) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {value:.3f}, the chapter prints {PRINTED[name]}")
    print(f"{len(got)} numbers were computed again")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if got != want[name]:
            faults.append(name)
            print("fault:", name, "has another sum than on the first day")
        print(name, got)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
