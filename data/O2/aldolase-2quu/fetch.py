#!/usr/bin/env python3
"""The ketone on lysine 229 of aldolase, from the entry 2QUU of the Protein Data Bank.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the source into FOLDER, check its sum, and compare it with extract/
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URLS = {"2QUU.pdb": "https://files.rcsb.org/view/2QUU.pdb"}
# the bonds that Chapter 7 speaks of, with their lengths in angstrom
LENGTHS = {("C2", "NZ"): 1.296, ("NZ", "CE"): 1.467, ("C2", "C3"): 1.532, ("C2", "C1"): 1.556, ("C3", "O3"): 1.421}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read():
    with open(os.path.join(HERE, "extract", "ketone-on-lysine.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = read()
    place = {r["atom"]: tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in rows}
    if len(rows) != 15 or len(place) != 15:
        fault("the file does not hold fifteen atoms")
    for (a, b), want in LENGTHS.items():
        if abs(math.dist(place[a], place[b]) - want) > 0.001:
            fault(f"{a} to {b}: the places give another length")
    print(len(rows), "atoms,", len(LENGTHS), "lengths")


def compare(out):
    with open(os.path.join(out, "2QUU.pdb"), encoding="utf-8") as f:
        atoms = {(line[21], line[22:26].strip(), line[12:16].strip()): (line[17:20].strip(), line[76:78].strip(), line[30:38].strip(), line[38:46].strip(), line[46:54].strip())
                 for line in f if line.startswith(("ATOM", "HETATM"))}
    for r in read():
        if atoms.get((r["chain"], r["residue"], r["atom"])) != (r["group"], r["element"], r["x_A"], r["y_A"], r["z_A"]):
            fault(f"{r['chain']} {r['residue']} {r['atom']}: not the numbers of the entry")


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
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
