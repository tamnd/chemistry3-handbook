"""Cut the data set lipid-sheet out of its source file again, and check it.

The source is POPC_0CHL.gro of Hubert Santuz, one moment of a computed sheet of 128 lipid molecules in water, on Zenodo (doi 10.5281/zenodo.14066, CC0 1.0).
The extract has twelve of the molecules, six of each layer, without their hydrogen atoms.

usage:
  python3 -I fetch.py DIR       download the file to DIR (1.5 MB), compare its sum, cut the twelve molecules out, compare, then check
  python3 -I fetch.py --check   check the extract only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://zenodo.org/records/14066/files/POPC_0CHL.gro"
SUM = "0df9fe6394eb52d54a760ad2eb7d834cd8307403d3c2975b6c924293cce73483"
HERE = os.path.dirname(os.path.abspath(__file__))
UPPER = (18, 31, 35, 50, 51, 52)
LOWER = (67, 71, 88, 103, 122, 124)
FIELDS = ["layer", "molecule", "atom", "x_nm", "y_nm", "z_nm"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def cut(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    out = []
    for line in lines[2:2 + int(lines[1])]:
        number, residue, atom = int(line[:5]), line[5:10].strip(), line[10:15].strip()
        if residue == "POPC" and number in UPPER + LOWER and not atom.startswith("H"):
            out.append(["upper" if number in UPPER else "lower", str(number), atom, *(line[a:a + 8].strip() for a in (20, 28, 36))])
    return out


def table():
    with open(os.path.join(HERE, "extract", "twelve.csv"), encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if rows[0] != FIELDS:
        fault("the first line of the table is not as expected")
    return rows[1:]


def check():
    rows = table()
    mol = {}
    for layer, number, atom, x, y, z in rows:
        mol.setdefault((layer, number), {})[atom] = (float(x), float(y), float(z))
    if len(rows) != 624 or len(mol) != 12 or any(len(m) != 52 for m in mol.values()):
        fault("the table does not have twelve molecules with 52 atoms")
    # the chains, and the head: each pair of neighbours must be as far apart as a bond is long
    pairs = [("N", "C12"), ("P", "O13"), ("P", "O14"), ("P", "O11"), ("P", "O12"), ("O11", "C1"), ("C1", "C2"), ("C2", "C3"), ("C2", "O21"), ("C3", "O31")]
    pairs += [(f"C2{i}", f"C2{i + 1}") for i in range(1, 18)] + [(f"C3{i}", f"C3{i + 1}") for i in range(1, 16)]
    for name, m in mol.items():
        for a, b in pairs:
            if not 0.125 < math.dist(m[a], m[b]) < 0.175:
                fault(f"{name}: {a} and {b} are {math.dist(m[a], m[b]):.3f} nm apart")
    up = [m["P"][2] for (layer, _), m in mol.items() if layer == "upper"]
    low = [m["P"][2] for (layer, _), m in mol.items() if layer == "lower"]
    gap = sum(up) / len(up) - sum(low) / len(low)
    if len(up) != 6 or len(low) != 6 or not 3.5 < gap < 4.5:
        fault("the two layers are not as expected")
    print(f"12 molecules, {len(rows)} atoms, {gap:.2f} nm between the phosphorus atoms of the two layers: " + ("good" if not faults else "not good"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "POPC_0CHL.gro")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != SUM:
            fault("the file is not the file of 2026-12-24")
            return
    rows = cut(path)
    if not os.path.exists(os.path.join(HERE, "extract", "twelve.csv")):
        with open(os.path.join(HERE, "extract", "twelve.csv"), "w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([FIELDS, *rows])
    if rows != table():
        fault("the extract is not what the program cuts out")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    if not faults:
        check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
