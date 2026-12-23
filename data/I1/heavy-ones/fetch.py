"""Fetch the sources of the data set heavy-ones, build the numbers of the chapter "Mercury and the Inert Pair" and check them.

Heats and Gibbs energies: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical Thermodynamic
Properties", National Bureau of Standards Technical Notes 270-3 (1968) and 270-4 (1969).
Ionization energies: NIST Atomic Spectra Database, version 5.12, single values, not fetched again by this program.
Mercury from mines: U.S. Geological Survey, Data Series 140, from an open copy of its tables.
Zinc finger: entry 1ZAA of the Protein Data Bank.

usage:
  python3 -I fetch.py DIR      download the four files to DIR and check their sums, then check the numbers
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
NBS = "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/"
FILES = {"nbstechnicalnote270-3.pdf": NBS + "nbstechnicalnote270-3.pdf",
         "nbstechnicalnote270-4.pdf": NBS + "nbstechnicalnote270-4.pdf",
         "mineral-statistics.csv": "https://raw.githubusercontent.com/datasets/us-mineral-statistics/main/data/mineral-statistics.csv",
         "1zaa.pdb": "https://files.rcsb.org/download/1ZAA.pdb"}
LIVING = {"mineral-statistics.csv"}                     # this file grows, so its sum may change and its rows are compared
CAL = 4.184                                             # J, the calorie of the source
EV = 96.48533212                                        # kJ/mol for 1 eV
FARADAY = 96.48533212                                   # kC/mol
ALPHA = 1 / 137.035999                                  # the first electron of hydrogen, as a share of the speed of light

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heats():
    """Enthalpies of formation, kJ/mol."""
    return {row["species"]: float(row["dfH_kcal"]) * CAL for row in read("heats.csv")}


def gibbs():
    """Gibbs energies of formation, kJ/mol."""
    return {row["species"]: float(row["dfG_kcal"]) * CAL for row in read("heats.csv") if row["dfG_kcal"]}


def ionization():
    """The first ionization energies of 17 elements in kJ/mol: ionization()["Pb"][3] is the fourth one."""
    keys = [f"I{i}_eV" for i in range(1, 6)]
    return {row["symbol"]: [float(row[k].strip("[]")) * EV for k in keys if row[k]] for row in read("ionization.csv")}


def mined():
    """World mine production of mercury, {year: tonnes}."""
    return {int(row["year"]): float(row["world_mine_t"]) for row in read("mercury-mined.csv")}


def speed(z):
    """The speed of the first electron of a nucleus z as a share of the speed of light, in the simple picture."""
    return z * ALPHA


def gamma(z):
    return 1 / math.sqrt(1 - speed(z) ** 2)


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    h, g, i = heats(), gibbs(), ionization()
    cl = h["Cl(g)"]
    out = {"Cl-Cl": 2 * cl}
    for m in ("Zn", "Cd", "Hg"):
        out[f"{m} to atoms"] = h[f"{m}(g)"]
        out[f"{m}, first two"] = sum(i[m][:2])
        out[f"{m}, third"] = i[m][2]
        out[f"{m}, potential"] = g[f"{m}2+(aq)"] / (2 * FARADAY)
        out[f"{m}, oxide"] = h[{"Zn": "ZnO(cr)", "Cd": "CdO(cr)", "Hg": "HgO(cr red)"}[m]]
    out["Hg2 2+, potential"] = g["Hg2 2+(aq)"] / (2 * FARADAY)
    out["Hg2 2+ falls apart"] = g["Hg2+(aq)"] - g["Hg2 2+(aq)"]
    out["Hg2Cl2 falls apart"] = g["HgCl2(cr)"] - g["Hg2Cl2(cr)"]
    for m, two in (("Si", "g"), ("Sn", "cr"), ("Pb", "cr")):
        out[f"{m}Cl4 loses Cl2"] = h[f"{m}Cl2({two})"] - h[f"{m}Cl4(liq)"]
        out[f"{m}Cl2 takes 2 Cl"] = h[f"{m}Cl2({two})"] + 2 * cl - h[f"{m}Cl4(liq)"]
    for m in ("Si", "Ge", "Sn", "Pb"):
        out[f"{m}-Cl mean"] = (h[f"{m}(g)"] + 4 * cl - h[f"{m}Cl4(liq)"]) / 4
        out[f"{m}, third and fourth"] = sum(i[m][2:4])
    for m in ("Al", "Ga", "In", "Tl"):
        out[f"{m}, second and third"] = sum(i[m][1:3])
    for m in ("As", "Sb", "Bi"):
        out[f"{m}, fourth and fifth"] = sum(i[m][3:5])
    out["GaCl3 loses Cl2, gases"] = h["GaCl(g)"] - h["GaCl3(g)"]
    out["InCl3 loses Cl2"] = h["InCl(cr)"] - h["InCl3(cr)"]
    out["TlCl3 loses Cl2"] = h["TlCl(cr)"] - h["TlCl3(cr)"]
    out["TlCl takes 2 Cl"] = out["TlCl3 loses Cl2"] + 2 * cl
    out["Tl3+/Tl+, potential"] = (g["Tl3+(aq)"] - g["Tl+(aq)"]) / (2 * FARADAY)
    dioxides = {"Si": ("SiO(g)", "SiO2(cr quartz)"), "Ge": ("GeO(cr brown)", "GeO2(cr hexagonal)"),
                "Sn": ("SnO(cr)", "SnO2(cr)"), "Pb": ("PbO(cr red)", "PbO2(cr)")}
    for m, (one, two) in dioxides.items():
        out[f"{m}O2 loses O"] = h[one] - h[two]
    out["Sb2O5 loses 2 O"] = h["Sb4O6(cr cubic)"] / 2 - h["Sb2O5(cr)"]
    for m in ("Sn", "Pb"):
        one, two = dioxides[m]
        out[f"{m} and its dioxide"] = 2 * h[one] - h[two]
        out[f"{m} and its dioxide, V"] = -out[f"{m} and its dioxide"] / (2 * FARADAY)
    out["SnBr4 loses Br2"] = h["SnBr2(cr)"] - h["SnBr4(cr)"]
    out["PbBr4 loses Br2, estimate"] = out["PbCl4 loses Cl2"] - (out["SnCl4 loses Cl2"] - out["SnBr4 loses Br2"])
    for m, z in (("Zn", 30), ("Cd", 48), ("Sn", 50), ("Cs", 55), ("Au", 79), ("Hg", 80), ("Pb", 82)):
        out[f"{m}, speed"] = speed(z)
        out[f"{m}, gamma"] = gamma(z)
        out[f"{m}, shrink in percent"] = 100 * (1 - 1 / gamma(z))
        out[f"{m}, shrink, first order"] = 50 * speed(z) ** 2
    out["Sn against Pb, squares"] = (50 / 82) ** 2
    m = mined()
    out["most mercury, t"] = max(m.values())
    out["year of most mercury"] = max(m, key=m.get)
    out["mercury in 2022, t"] = m[2022]
    out["mercury since 1900, t"] = sum(m.values())
    return out


PRINTED = {}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:28} {value:12.4f}")
        if name in PRINTED:
            words = PRINTED[name]
            digits = len(words.partition(".")[2])
            if abs(value - float(words)) > 0.5001 * 10 ** -digits:
                faults.append(name)
                print(f"fault: {name} is {value:.4f}, the chapter prints {words}")
    for name in set(PRINTED) - set(got):
        faults.append(name)
        print("fault: nothing computes", name)
    zinc = {(row["number"], row["atom"]): [float(row[k]) for k in ("x_A", "y_A", "z_A")] for row in read("zinc-finger.csv")}
    for who, want in ((("37", "SG"), 2.34), (("40", "SG"), 2.21), (("53", "NE2"), 2.00), (("57", "NE2"), 2.01)):
        d = math.dist(zinc[who], zinc[("202", "ZN")])
        if abs(d - want) > 0.0051:
            faults.append(who)
            print(f"fault: {who} is {d:.3f} angstrom from the zinc ion and not {want}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def compare(out):
    """The rows of the open copy of Data Series 140 against ours."""
    with open(os.path.join(out, "mineral-statistics.csv"), encoding="utf-8") as f:
        there = {int(r["year"]): float(r["value"]) for r in csv.DictReader(f)
                 if r["commodity"] == "Mercury" and r["measure"] == "World production" and r["value"]}
    for year, value in mined().items():
        if there.get(year) != value:
            faults.append(year)
            print(f"fault: {year}: the source has {there.get(year)}, the table {value}")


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
        if name not in LIVING and got != want[name]:
            faults.append(name)
            print("fault:", name, "has another sum than on the first day")
        print(name, got)
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
