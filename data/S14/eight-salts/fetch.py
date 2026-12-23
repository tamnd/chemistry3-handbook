#!/usr/bin/env python3
"""Eight salts with the lattice of rock salt: the edge of the cell, the charges and the melting point, from five reports.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the five reports into FOLDER, and check their sums and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LEGACY = "https://nvlpubs.nist.gov/nistpubs/Legacy/"
URLS = {
    "report.pdf": "https://pubs.usgs.gov/bul/2131/report.pdf",
    "nbscircular539v1.pdf": LEGACY + "circ/nbscircular539v1.pdf",
    "nbscircular539v2.pdf": LEGACY + "circ/nbscircular539v2.pdf",
    "nbscircular539v4.pdf": LEGACY + "circ/nbscircular539v4.pdf",
    "nbsmonograph68.pdf": LEGACY + "MONO/nbsmonograph68.pdf",
}
MASS = {"K": 39.0983, "Na": 22.98977, "Ag": 107.8682, "Ca": 40.078, "Mg": 24.305,
        "Br": 79.904, "Cl": 35.45, "F": 18.99840, "O": 15.999}
DENSITY = {"NaCl": 2.163, "MgO": 3.58, "KBr": 2.75, "AgCl": 5.57}      # g/cm3, from the volume of a mole in Bulletin 2131, Table 1
AVOGADRO = 6.02214076e23
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "salts.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def salts():
    """Name, charge, distance in pm, pull against table salt, melting point in degrees Celsius."""
    rows = table("extract")
    d = {r["salt"]: float(r["cell_edge_angstrom"]) * 50 for r in rows}
    return [(r["salt"], int(r["charge"]), d[r["salt"]], int(r["charge"]) ** 2 * d["NaCl"] / d[r["salt"]],
             float(r["melting"]) - (273.15 if r["unit"] == "K" else 0)) for r in rows]


def check():
    if table("extract") != table("typed-again"):
        fault("the two readings differ")
    rows = {s[0]: s for s in salts()}
    if len(rows) != 8:
        fault("there are not eight salts")
    for name, value in DENSITY.items():
        metal = name[:2] if name[:2] in MASS else name[:1]
        edge = rows[name][2] * 2e-10
        density = 4 * (MASS[metal] + MASS[name[len(metal):]]) / AVOGADRO / edge ** 3
        if abs(density / value - 1) > 0.005:
            fault(f"{name}: the cell gives {density:.3f} g/cm3, the volume of a mole gives {value}")
    line = sorted((s for s in rows.values() if not s[0].startswith("Ag")), key=lambda s: s[3])
    if [s[4] for s in line] != sorted(s[4] for s in line):
        fault("the six salts without silver are not in the order of their pull")
    for s in sorted(rows.values(), key=lambda s: s[3]):
        print(f"{s[0]:5} charge {s[1]}  {s[2]:.1f} pm  pull {s[3]:.3f}  melts at {s[4]:.0f} degrees Celsius")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name, url in URLS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
                f.write(page.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(name + " is not the file that we read")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
