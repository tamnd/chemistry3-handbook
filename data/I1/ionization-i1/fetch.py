"""Ask the NIST database for the ionization energies of the data set ionization-i1, compare them, and check the numbers
of the chapter "The Table as a Map".

Ionization energies: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database.
Heats and entropies of the carbonates: National Bureau of Standards Technical Note 270, parts 3, 6 and 8.

usage:
  python3 -I fetch.py DIR      ask the database again, write its answers to DIR, compare them, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-23.
"""

import csv
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://physics.nist.gov/cgi-bin/ASD/ie.pl"
SPECTRA = ("H-Ba I-V", "La I-III", "Hf-Rn I-V", "Fr-Ra I")
EV = 96.48533212                                        # kJ/mol for one electronvolt per atom
CAL = 4.184                                             # J, the calorie of the source
GROUP = {13: "B Al Ga In Tl", 14: "C Si Ge Sn Pb", 15: "N P As Sb Bi", 3: "B Al Sc Y La"}

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def prices():
    """The ionization energies in kJ/mol: symbol to a list of the first, the second and so on."""
    out = {}
    for row in read("ionization.csv"):
        out[row["symbol"]] = [float(row[c]) * EV for c in ("I", "II", "III", "IV", "V") if row[c]]
    return out


def numbers():
    """Every number of the chapter that comes from the two tables, by name."""
    p = prices()
    out = {f"first of {s}": v[0] for s, v in p.items()}
    for group, count in ((13, 3), (3, 3), (14, 4), (15, 5)):
        for s in GROUP[group].split():
            out[f"sum of {count} of {s}"] = sum(p[s][:count])
    h = {r["species"]: float(r["dfH_kcal"]) * CAL for r in read("carbonates.csv")}
    s = {r["species"]: float(r["S_cal"]) * CAL for r in read("carbonates.csv")}
    for solid, oxide in (("Li2CO3", "Li2O"), ("Na2CO3", "Na2O"), ("MgCO3", "MgO")):
        dh = h[oxide] + h["CO2(g)"] - h[solid]
        ds = s[oxide] + s["CO2(g)"] - s[solid]
        out[solid + ", H"], out[solid + ", S"], out[solid + ", T"] = dh, ds, 1000 * dh / ds
    return out


PRINTED = {
    "first of H": 1312.0, "first of Li": 520.2, "first of Na": 495.8, "first of K": 418.8, "first of Rb": 403.0,
    "first of Cs": 375.7, "first of Fr": 393.0, "first of Be": 899.5, "first of Mg": 737.7, "first of Ca": 589.8,
    "first of Sr": 549.5, "first of Ba": 502.8, "first of Ra": 509.3, "first of Zn": 906.4, "first of Cd": 867.8,
    "first of Hg": 1007.1, "first of B": 800.6, "first of Al": 577.5, "first of Ga": 578.8, "first of In": 558.3,
    "first of Tl": 589.4, "first of C": 1086.5, "first of Si": 786.5, "first of Ge": 762.2, "first of Sn": 708.6,
    "first of Pb": 715.6, "first of N": 1402.3, "first of P": 1011.8, "first of As": 944.5, "first of Sb": 830.6,
    "first of Bi": 702.9, "first of O": 1313.9, "first of S": 999.6, "first of Se": 941.0, "first of Te": 869.3,
    "first of Po": 812.2, "first of F": 1681.0, "first of Cl": 1251.2, "first of Br": 1139.9, "first of I": 1008.4,
    "first of At": 899.0, "first of He": 2372.3, "first of Ne": 2080.7, "first of Ar": 1520.6, "first of Kr": 1350.8,
    "first of Xe": 1170.4, "first of Rn": 1037.1, "first of Sc": 633.1, "first of Y": 599.9, "first of La": 538.1,
    "sum of 3 of B": 6887, "sum of 3 of Al": 5139, "sum of 3 of Ga": 5523, "sum of 3 of In": 5085,
    "sum of 3 of Tl": 5441, "sum of 3 of Sc": 4257, "sum of 3 of Y": 3760, "sum of 3 of La": 3468,
    "sum of 4 of C": 14282, "sum of 4 of Si": 9951, "sum of 4 of Ge": 9997, "sum of 4 of Sn": 8995,
    "sum of 4 of Pb": 9332, "sum of 5 of N": 25756, "sum of 5 of P": 17071, "sum of 5 of As": 16368,
    "sum of 5 of Sb": 14411, "sum of 5 of Bi": 14452,
    "Li2CO3, H": 224.4, "Li2CO3, S": 160.8, "Li2CO3, T": 1395, "Na2CO3, H": 323.0, "Na2CO3, S": 153.7,
    "Na2CO3, T": 2101, "MgCO3, H": 100.6, "MgCO3, S": 174.9, "MgCO3, T": 575,
}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:18} {value:10.2f}")
        near = 0.6 if PRINTED[name] >= 1300 and name[:3] == "sum" or name.endswith("T") else 0.06
        if abs(value - PRINTED[name]) > near:
            faults.append(name)
            print(f"fault: {name} is {value:.2f}, the chapter prints {PRINTED[name]}")
    print(f"{len(got)} numbers were computed again")


def ask(spectra):
    form = {"spectra": spectra, "submit": "Retrieve Data", "units": 1, "format": 2, "order": 0, "at_num_out": "on",
            "sp_name_out": "on", "ion_charge_out": "on", "el_name_out": "on", "e_out": 0, "unc_out": 1}
    request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(form), headers={"User-Agent": "chemistry3 data check"})
    with urllib.request.urlopen(request, timeout=300) as r:
        return r.read().decode("utf-8")


def answers(folder):
    """The answers of the database: symbol to (numbers, uncertainty of the first, marks)."""
    out = {}
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".csv"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            for row in csv.reader(f):
                c = [x.strip('="') for x in row]
                if len(c) > 7 and c[0].isdigit() and c[5]:
                    symbol, stage = c[1].split(" ")
                    out.setdefault(symbol, {})[stage] = (c[5], c[7], c[4])
    return out


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for spectra in SPECTRA:
        path = os.path.join(out, spectra.replace(" ", "-") + ".csv")
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(ask(spectra))
    new = answers(out)
    for row in read("ionization.csv"):
        for stage in ("I", "II", "III", "IV", "V"):
            if row[stage] and row[stage] != new[row["symbol"]][stage][0]:
                faults.append(row["symbol"])
                print("fault:", row["symbol"], stage, "was", row[stage], "and is now", new[row["symbol"]][stage][0])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    print("faults:", len(faults))
    sys.exit(1 if faults else 0)
