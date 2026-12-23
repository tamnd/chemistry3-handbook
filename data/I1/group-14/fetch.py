"""Fetch the sources of the data set group-14, build the numbers of the chapter "Carbon to Lead" and check them.

Heats and entropies: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical Thermodynamic
Properties", National Bureau of Standards Technical Note 270-3 (1968).
Cells and densities: H. E. Swanson and others, "Standard X-ray Diffraction Powder Patterns", National Bureau of Standards
Circular 539, volumes 1 and 2 (1953).

usage:
  python3 -I fetch.py DIR      download the three reports to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nvlpubs.nist.gov/nistpubs/Legacy/"
FILES = {"nbstechnicalnote270-3.pdf": BASE + "TN/nbstechnicalnote270-3.pdf",
         "nbscircular539v1.pdf": BASE + "circ/nbscircular539v1.pdf",
         "nbscircular539v2.pdf": BASE + "circ/nbscircular539v2.pdf"}
CAL = 4.184                                             # J, the calorie of the source
AVOGADRO = 6.02214076e23
MASS = {"diamond": 12.011, "tin gray": 118.71, "tin white": 118.71}

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heats():
    """Enthalpies of formation, kJ/mol."""
    return {row["species"]: float(row["dfH_kcal"]) * CAL for row in read("heats.csv")}


def entropies():
    """Standard entropies, J/(K mol)."""
    return {row["species"]: float(row["S_cal"]) * CAL for row in read("heats.csv") if row["S_cal"]}


def numbers():
    """Every number of the chapter that comes from the two tables, by name."""
    h, s = heats(), entropies()
    atoms = {"CO2": h["C(g)"] + 2 * h["O(g)"], "SiO2": h["Si(g)"] + 2 * h["O(g)"], "GeO2": h["Ge(g)"] + 2 * h["O(g)"]}
    out = {
        "C=O in CO2": (atoms["CO2"] - h["CO2(g)"]) / 2,
        "Si=O in SiO2 gas": (atoms["SiO2"] - h["SiO2(g)"]) / 2,
        "Si-O in quartz": (atoms["SiO2"] - h["SiO2(cr quartz)"]) / 4,
        "Ge-O in GeO2": (atoms["GeO2"] - h["GeO2(cr hexagonal)"]) / 4,
        "SiO2 gas over quartz": h["SiO2(g)"] - h["SiO2(cr quartz)"],
        "glass over quartz": h["SiO2(glass)"] - h["SiO2(cr quartz)"],
        "diamond over graphite, H": h["C(cr diamond)"],
        "diamond over graphite, S": s["C(cr diamond)"] - s["C(cr graphite)"],
        "tin, H": h["Sn(cr white)"] - h["Sn(cr gray)"],
        "tin, S": s["Sn(cr white)"] - s["Sn(cr gray)"],
        "SnCl4 loses Cl2": h["SnCl2(cr)"] - h["SnCl4(liq)"],
        "PbCl4 loses Cl2": h["PbCl2(cr)"] - h["PbCl4(liq)"],
        "CO2 loses O": h["CO(g)"] - h["CO2(g)"],
        "SiO2 loses O": h["SiO(g)"] - h["SiO2(cr quartz)"],
        "GeO2 loses O": h["GeO(cr brown)"] - h["GeO2(cr hexagonal)"],
        "SnO2 loses O": h["SnO(cr)"] - h["SnO2(cr)"],
        "PbO2 loses O": h["PbO(cr red)"] - h["PbO2(cr)"],
    }
    for x, one, two in (("C", "CH4(g)", "C2H6(g)"), ("Si", "SiH4(g)", "Si2H6(g)"), ("Ge", "GeH4(g)", "Ge2H6(g)")):
        to_hydrogen = (h[x + "(g)"] + 4 * h["H(g)"] - h[one]) / 4
        out[f"{x}-{x}"] = 2 * h[x + "(g)"] + 6 * h["H(g)"] - h[two] - 6 * to_hydrogen
    out["Sn-Sn in gray tin"] = (h["Sn(g)"] - h["Sn(cr gray)"]) / 2
    out["tin, T"] = 1000 * out["tin, H"] / out["tin, S"]
    return out


PRINTED = {"C=O in CO2": 804.3, "Si=O in SiO2 gas": 638.1, "Si-O in quartz": 466.2, "Ge-O in GeO2": 356.5,
           "SiO2 gas over quartz": 588.8, "glass over quartz": 7.4, "diamond over graphite, H": 1.897,
           "diamond over graphite, S": -3.364, "tin, H": 2.092, "tin, S": 7.406, "tin, T": 282.5, "SnCl4 loses Cl2": 186.2,
           "PbCl4 loses Cl2": -30.1, "CO2 loses O": 283.0, "SiO2 loses O": 811.4, "GeO2 loses O": 338.9, "SnO2 loses O": 295.0,
           "PbO2 loses O": 58.4, "C-C": 330.8, "Si-Si": 198.9, "Ge-Ge": 162.1, "Sn-Sn in gray tin": 152.1}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:26} {value:10.3f}")
        if abs(value - PRINTED[name]) > 0.06:
            faults.append(name)
            print(f"fault: {name} is {value:.3f}, the chapter prints {PRINTED[name]}")
    for row in read("cells.csv"):
        a, c = float(row["a_A"]), float(row["c_A"] or row["a_A"])
        density = int(row["atoms"]) * MASS[row["crystal"]] / AVOGADRO / (a * a * c * 1e-24)
        if abs(density / float(row["density"]) - 1) > 0.001:
            faults.append(row["crystal"])
            print(f"fault: the cell of {row['crystal']} gives {density:.3f} g/cm3, the page prints {row['density']}")
    print(f"{len(got)} numbers and 3 cells were computed again")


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
