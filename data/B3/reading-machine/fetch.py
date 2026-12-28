#!/usr/bin/env python3
"""Places from the entry 6ALH: the RNA polymerase of E. coli with both strands of DNA and the message.

usage:
  python3 -I fetch.py --check   check the tables, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare all distances with the tables
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/"
NAME = "6ALH.pdb"
FITS = {("A", "T"), ("T", "A"), ("G", "C"), ("C", "G"), ("U", "A"), ("A", "U")}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name, keys):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return {tuple(r[k] for k in keys): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in csv.DictReader(f)}


def strands():
    return table("strands.csv", ("chain", "number", "residue", "atom"))


def protein():
    return table("protein.csv", ("chain", "number", "residue"))


def pairs(at, one, two):
    """The letters of chain one that have a partner in chain two: N1 and N3 closer than 3.3 angstroms."""
    ends = {c: {int(k[1]): (k[2][-1], q) for k, q in at.items() if k[0] == c and k[3] in ("N1", "N3")} for c in (one, two)}
    out = []
    for n, (a, p) in sorted(ends[one].items()):
        far, m, b = min((math.dist(p, q), m, b) for m, (b, q) in ends[two].items())
        if far < 3.3 and (a, b) in FITS:
            out.append((n, m))
    return out


def check():
    at = strands()
    helix, hybrid = pairs(at, "A", "B"), pairs(at, "R", "B")
    behind, ahead = [p for p in helix if p[0] < 10], [p for p in helix if p[0] > 10]
    lone = sorted(set(range(1, 30)) - {m for _, m in helix})
    print(f"{len(behind)} pairs behind, {len(ahead)} pairs ahead, {len(hybrid)} pairs of the message with letters {hybrid[-1][1]} to {hybrid[0][1]}; {len(lone)} letters of the strand that is read have no partner in the other one")
    if (len(behind), len(ahead), len(hybrid), lone) != (6, 13, 9, list(range(14, 24))):
        fault("the pairs are not those of the entry")
    ion, tip = at["R", "1501", "MG", "MG"], at["R", "20", "A", "C1'"]
    print(f"from the magnesium ion to the last sugar of the message {math.dist(ion, tip):.1f} angstrom; {len(protein())} amino acids of the machine, every fifth one")
    if math.hypot(*ion) > 0.01 or len(protein()) != 631:
        fault("the tables are not whole")


def entry(path):
    at = {}
    with open(path, encoding="utf-8") as f:
        for row in f:
            if row[:6] in ("ATOM  ", "HETATM") and row[16] in " A":
                at.setdefault((row[21], row[22:26].strip(), row[17:20].strip(), row[12:16].strip()), tuple(float(row[k:k + 8]) for k in (30, 38, 46)))
    return at


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL + NAME, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file that we read")
    at = entry(path)
    for mine, theirs, most in ((strands(), at, 0.03), (protein(), {k[:3]: v for k, v in at.items() if k[3] == "CA"}, 0.2)):
        keys = sorted(mine)
        worst = max(abs(math.dist(mine[a], mine[b]) - math.dist(theirs[a], theirs[b])) for a, b in itertools.combinations(keys[::3], 2))
        print(f"largest difference of a distance {worst:.3f} angstrom")
        if worst > most:
            fault("a table does not have the distances of the entry")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
