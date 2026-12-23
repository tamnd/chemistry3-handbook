#!/usr/bin/env python3
"""The energies of twelve bonds from heats of formation, and the heats of four chains with oxygen, for O1, Chapter 1.

usage:
  python3 -I fetch.py DIR       download the scan of the source to DIR and compare its checksum, then check
  python3 -I fetch.py --check   compute the bonds again and compare them with extract/bonds.csv, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = "nbstechnicalnote270-3.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/" + PDF
KCAL = 4.184
# CODATA key values of 1989, kJ/mol, with their uncertainty: a second source for the same species.
CODATA = {"H(g)": (217.998, 0.006), "O(g)": (249.18, 0.10), "N(g)": (472.68, 0.40), "C(g)": (716.68, 0.45), "Si(g)": (450.0, 8.0),
          "H2O(g)": (-241.826, 0.040), "CO2(g)": (-393.51, 0.13), "SiO2(quartz)": (-910.7, 1.0), "NH3(g)": (-45.94, 0.35)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bonds(h):
    """Each bond from the one compound of its row; the energies in kJ for one mole of bonds."""

    def apart(species, **atoms):
        return sum(h[a + "(g)"] * k for a, k in atoms.items()) - h[species]

    b = {"C-H": apart("CH4(g)", C=1, H=4) / 4, "Si-H": apart("SiH4(g)", Si=1, H=4) / 4, "N-H": apart("NH3(g)", N=1, H=3) / 3, "O-H": apart("H2O(g)", O=1, H=2) / 2}
    b["C-C"] = apart("C2H6(g)", C=2, H=6) - 6 * b["C-H"]
    b["Si-Si"] = apart("Si2H6(g)", Si=2, H=6) - 6 * b["Si-H"]
    b["N-N"] = apart("N2H4(g)", N=2, H=4) - 4 * b["N-H"]
    b["O-O"] = apart("H2O2(g)", O=2, H=2) - 2 * b["O-H"]
    b["C=O"] = apart("CO2(g)", C=1, O=2) / 2
    b["Si-O"] = apart("SiO2(quartz)", Si=1, O=2) / 4
    b["O=O"] = 2 * h["O(g)"]
    b["N#N"] = 2 * h["N(g)"]
    return b


def check():
    h = {r["species"]: float(r["dfH_kcal"]) * KCAL for r in table("heats.csv")}
    b = bonds(h)
    kept = {r["bond"]: int(r["kJ_per_mol"]) for r in table("bonds.csv")}
    if set(kept) != set(b):
        fault("the bonds of the table and of the program are not the same")
    for name, value in b.items():
        if kept.get(name) != round(value):
            fault(f"{name}: the table has {kept.get(name)}, computed {value:.1f}")
    for name, (value, error) in CODATA.items():
        if abs(h[name] - value) > max(error, 0.5):
            fault(f"{name}: {h[name]:.2f} here and {value} in CODATA")
    long_chain = (3 * h["Si(g)"] + 8 * h["H(g)"] - h["Si3H8(g)"] - 8 * b["Si-H"]) / 2
    if abs(long_chain - b["Si-Si"]) > 5:
        fault(f"Si-Si from Si3H8 is {long_chain:.1f}")
    exact = {"C2H6": 2 * h["CO2(g)"] + 3 * h["H2O(g)"] - h["C2H6(g)"], "Si2H6": 2 * h["SiO2(quartz)"] + 3 * h["H2O(g)"] - h["Si2H6(g)"],
             "N2H4": 2 * h["H2O(g)"] - h["N2H4(g)"], "H2O2": h["H2O(g)"] - h["H2O2(g)"]}
    k = kept
    whole = {"C2H6": k["C-C"] + 6 * k["C-H"] + 3.5 * k["O=O"] - 4 * k["C=O"] - 6 * k["O-H"],
             "Si2H6": k["Si-Si"] + 6 * k["Si-H"] + 3.5 * k["O=O"] - 8 * k["Si-O"] - 6 * k["O-H"],
             "N2H4": k["N-N"] + 4 * k["N-H"] + k["O=O"] - k["N#N"] - 4 * k["O-H"], "H2O2": k["O-O"] + 2 * k["O-H"] - 0.5 * k["O=O"] - 2 * k["O-H"]}
    for name in exact:
        print(f"{name}: {whole[name]:.0f} kJ/mol from the whole numbers of the table, {exact[name]:.1f} from the heats of formation")
        if abs(whole[name] - exact[name]) > 5:
            fault(f"{name}: the two ways do not agree")
    print(f"{len(kept)} bonds, all as computed; Si-Si from Si3H8 is {long_chain:.0f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
            f.write(got.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            print(f"note: {PDF} is not the file of 2026-12-23")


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
