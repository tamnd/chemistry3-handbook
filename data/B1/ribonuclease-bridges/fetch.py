#!/usr/bin/env python3
"""The sulfur bridges of ribonuclease, from the entry 7RSA of the Protein Data Bank, and the melting of the protein with one bridge missing: the numbers of
Volume B1, Chapter 5.

usage:
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare it with extract/
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URLS = {"7RSA.pdb": "https://files.rcsb.org/download/7RSA.pdb"}
CYSTEINES = (26, 40, 58, 65, 72, 84, 95, 110)
# the table of the chapter, row by row, in ångström
TABLE = (13.1, 23.6, 23.4, 22.1, 2.0, 12.4, 23.3, 29.6, 26.8, 26.2, 12.7, 2.0, 28.9, 10.7, 9.5, 21.9, 29.1, 2.0, 2.0, 21.7, 27.0, 8.7, 20.3, 26.4, 7.6, 11.9, 21.6, 28.5)
# bridge: Tm in K and heat in kJ/mol as printed, then the balance at 25 °C and the open share
MELTING = {"all": (335, 476, -52, 7e-10), "65-72": (316, 384, -22, 1.6e-4), "40-95": (312, 323, -14, 0.003), "26-84": (300, 294, -1.8, 0.32), "58-110": (299, 190, -0.5, 0.45)}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    at = {(int(r["residue"]), r["atom"]): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in read("atoms.csv")}
    if sorted(n for n, a in at if a == "CA") != list(range(1, 125)):
        fault("the chain does not have the residues 1 to 124")
    if tuple(sorted(n for n, a in at if a == "SG")) != CYSTEINES:
        fault("the cysteines are not those of the chapter")
    pairs = {(a, b): math.dist(at[a, "SG"], at[b, "SG"]) for a, b in itertools.combinations(CYSTEINES, 2)}
    for (pair, r), printed in zip(pairs.items(), TABLE):
        if abs(r - printed) > 0.0501:
            fault(f"{pair}: {r:.2f}, and the chapter prints {printed}")
    print("bridges:", [(p, round(r, 2)) for p, r in pairs.items() if r < 2.2], "next:", min((r, p) for p, r in pairs.items() if r > 2.2))
    near = min(math.dist(at[12, a], at[119, b]) for a in ("ND1", "NE2") for b in ("ND1", "NE2"))
    print(f"histidine 12 to histidine 119, nearest N: {near:.2f}")
    if abs(near - 6.3) > 0.05:
        fault("the chapter prints 6.3 ångström")
    for r in read("melting.csv"):
        tm, heat, balance, share = MELTING[r["missing_bridge"]]
        k, q = float(r["Tm_C"]) + 273.15, float(r["heat_kcal_mol"]) * 4.184
        if round(k) != tm or round(q) != heat:
            fault(f"{r['missing_bridge']}: {k:.1f} K and {q:.1f} kJ/mol")
        g = -heat * (1 - 298.15 / tm)
        f = 1 / (1 + math.exp(-g / (8.314462618e-3 * 298.15)))
        print(f"{r['missing_bridge']}: {g:.2f} kJ/mol, open {f:.2g}")
        if abs(g - balance) > (0.5 if balance < -10 else 0.05) or abs(f / share - 1) > 0.2:
            fault(f"{r['missing_bridge']}: the chapter prints {balance} and {share}")


def compare(out):
    atoms = {}
    with open(os.path.join(out, "7RSA.pdb"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("ATOM") and line[16] in " A":
                atoms[line[22:26].strip(), line[12:16].strip()] = (line[17:20].title(), *(line[k:k + 8].strip() for k in (30, 38, 46)))
    for r in read("atoms.csv"):
        if atoms[r["residue"], r["atom"]] != (r["name"], r["x_A"], r["y_A"], r["z_A"]):
            fault(f"residue {r['residue']} {r['atom']}: not the numbers of the entry")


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
