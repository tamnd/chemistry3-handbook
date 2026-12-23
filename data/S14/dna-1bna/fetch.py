#!/usr/bin/env python3
"""Two pairs of a piece of DNA, from the entry 1BNA of the Protein Data Bank.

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
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


URLS = {"1BNA.pdb": "https://files.rcsb.org/view/1BNA.pdb"}
LETTERS = "CGCGAATTCGCG"
LINES = {"AT": ["N6-O4", "N1-N3"], "CG": ["N4-O6", "N3-N1", "O2-N2"]}


def check():
    lines = read("dotted-lines.csv")
    want = [(str(n), "AT" if c in "AT" else "CG", a) for n, c in enumerate(LETTERS, 1) for a in LINES["AT" if c in "AT" else "CG"]]
    if [(r["pair"], r["letters"], r["atoms"]) for r in lines] != want:
        fault("the dotted lines are not those of the twelve letters")
    if not all(2.55 < float(r["length_A"]) < 3.30 for r in lines):
        fault("a dotted line is too short or too long")
    place = {(r["pair"], r["base"], r["atom"]): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in read("two-pairs.csv")}
    for r in lines:
        first, second = r["atoms"].split("-")
        p, q = place.get((r["pair"], r["letters"][0], first)), place.get((r["pair"], r["letters"][1], second))
        if p and q and abs(math.dist(p, q) - float(r["length_A"])) > 0.006:
            fault(f"pair {r['pair']}, {r['atoms']}: the places give another length")
    print(len(lines), "dotted lines in twelve pairs")


def compare(out):
    with open(os.path.join(out, "1BNA.pdb"), encoding="utf-8") as f:
        atoms = {(line[21], line[22:26].strip(), line[12:16].strip()): (line[17:20].strip()[-1], line[30:38].strip(), line[38:46].strip(), line[46:54].strip())
                 for line in f if line.startswith("ATOM")}
    for r in read("two-pairs.csv"):
        if atoms[(r["chain"], r["residue"], r["atom"])] != (r["base"], r["x_A"], r["y_A"], r["z_A"]):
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
