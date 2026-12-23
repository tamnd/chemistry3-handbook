"""Check the data set noble-prices, and read the six atoms again from the source.

Six atoms: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, version 5.12.
The oxygen molecule: P. J. Linstrom and W. G. Mallard, NIST Chemistry WebBook.

usage:
  python3 -I fetch.py DIR      ask the Atomic Spectra Database for the six atoms, keep the answer in DIR, compare, then check
  python3 -I fetch.py --check  check the numbers only, without the network

The answer of the database is not kept in this folder, because its tables are Standard Reference Data.
Date of the first reading: 2026-12-23.
"""

import csv
import hashlib
import os
import re
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FORM = "https://physics.nist.gov/cgi-bin/ASD/ie.pl?"
ATOMS = {"He": "Helium", "Ne": "Neon", "Ar": "Argon", "Kr": "Krypton", "Xe": "Xenon", "Rn": "Radon"}
EV = 96.48533212                                        # kJ/mol for 1 eV
PRINTED = {"He": 2372.3, "Ne": 2080.7, "Ar": 1520.6, "Kr": 1350.8, "Xe": 1170.4, "Rn": 1037.1, "O2": 1164.5}
MORE = {"He": 1207.8, "Ne": 916.1, "Ar": 356.0, "Kr": 186.2, "Xe": 5.8, "Rn": -127.5}   # kJ/mol more than oxygen
LOSS = {(420, 441): 23.1, (380, 399): 25.0, (460, 483): 21.5}   # kJ/mol, a crystal with ions 5 % farther apart

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read():
    with open(os.path.join(HERE, "extract", "ionization.csv"), encoding="utf-8") as f:
        return {row["species"]: float(row["I1_eV"]) for row in csv.DictReader(f)}


def lattice(r):
    """The lattice enthalpy in kJ/mol of a salt with ions r pm apart, by the formula of Kapustinskii for charges 1 and 1."""
    return 2 * 121380 / r * (1 - 34.5 / r)


def check():
    price = {species: value * EV for species, value in read().items()}
    if list(price) != list(PRINTED):
        fault("the table has other rows than the chapter")
    for species, value in PRINTED.items():
        if abs(price[species] - value) > 0.051:
            fault(f"{species}: {price[species]:.2f} kJ/mol, the chapter prints {value}")
    for species, value in MORE.items():
        if abs(price[species] - price["O2"] - value) > 0.051:
            fault(f"{species} less oxygen: {price[species] - price['O2']:.2f} kJ/mol, the chapter prints {value}")
    for (near, far), value in LOSS.items():
        if abs(lattice(near) - lattice(far) - value) > 0.11:
            fault(f"{near} to {far} pm: {lattice(near) - lattice(far):.2f} kJ/mol, the chapter prints {value}")
    for species, value in (("Xe", 29), ("Kr", 209), ("Ar", 379)):
        got = price[species] - price["O2"] + lattice(420) - lattice(441)
        if abs(got - value) > 0.6:
            fault(f"the bet with {species}: {got:.1f} kJ/mol, the chapter prints {value}")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (row.split() for row in f if "/" in row):   # the others are the answers of the database
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    fault(f"{name} has another sum")
    print(f"{len(price)} prices, {len(MORE)} differences and {len(LOSS)} steps of a lattice were compared")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    ask = {"spectra": ", ".join(f"{s} I" for s in ATOMS), "units": 1, "at_num_out": "on", "el_name_out": "on",
           "e_out": 0, "unc_out": "on", "format": 2, "submit": "Retrieve Data"}
    request = urllib.request.Request(FORM + urllib.parse.urlencode(ask), headers={"User-Agent": "chemistry3 data check"})
    with urllib.request.urlopen(request, timeout=120) as r:
        text = r.read().decode("utf-8", "replace")
    with open(os.path.join(out, "ie.csv"), "w", encoding="utf-8") as f:
        f.write(text)
    mine = read()
    for species, name in ATOMS.items():
        line = next((row for row in text.splitlines() if name in row), "")
        cells = [float(x) for x in re.findall(r'"(\d+\.\d+)"', line)]
        if not cells:
            fault(f"no value for {species} in the answer")
        elif abs(cells[0] - mine[species]) > 2e-6:
            fault(f"{species}: the database has {cells[0]}, the table {mine[species]}")
        else:
            print(species, cells[0], "agrees")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
