#!/usr/bin/env python3
"""Places from three structures of machines that copy DNA: the working place of 2FMS, the ring of 3BEP and one length from 1KLN.

usage:
  python3 -I fetch.py --check   check the tables, without the network
  python3 -I fetch.py FOLDER    get the three entries into FOLDER, check their sums, and compare all distances with the tables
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
FILES = ("1KLN.pdb", "2FMS.pdb", "3BEP.pdb")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name, keys):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return {tuple(r[k] for k in keys): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in csv.DictReader(f)}


def pocket():
    return table("pocket.csv", ("residue", "number", "atom"))


def ring():
    return table("ring.csv", ("chain", "number", "residue", "atom"))


def angle(p, q, r):
    u, v = [a - b for a, b in zip(p, q)], [a - b for a, b in zip(r, q)]
    return math.degrees(math.acos(sum(a * b for a, b in zip(u, v)) / math.hypot(*u) / math.hypot(*v)))


def check():
    at = pocket()
    o, p, n = at["DC", "10", "O3'"], at["DUP", "338", "PA"], at["DUP", "338", "N3A"]
    one, two = at["MG", "339", "MG"], at["MG", "340", "MG"]
    print(f"{len(at)} atoms in the working place; O3' to P {math.dist(o, p):.2f}, magnesium to magnesium {math.dist(one, two):.2f} angstrom, O3'-P-N {angle(o, p, n):.0f} degrees")
    if len(at) != 66 or not 3.3 < math.dist(o, p) < 3.5 or not 3.3 < math.dist(one, two) < 3.6 or not 155 < angle(o, p, n) < 165:
        fault("the working place is not that of the entry")
    for m in (one, two):
        near = [math.dist(m, q) for k, q in at.items() if q != m and k[2][0] in "ON" and math.dist(m, q) < 2.6]
        if len(near) != 6 or min(near) < 1.9 or max(near) > 2.35:
            fault("an ion does not have six oxygen atoms round it")
    at = ring()
    beads = [q for k, q in at.items() if k[3] == "CA"]
    wide = [math.hypot(q[0], q[1]) for q in beads]
    print(f"{len(beads)} amino acids in the ring; the hole is {2 * min(wide) / 10:.1f} nm wide from bead to bead, the ring {2 * max(wide) / 10:.1f} nm")
    if len(beads) != 732 or not 13 < min(wide) < 19 or not 40 < max(wide) < 50:
        fault("the ring is not that of the entry")
    pairs = [(at[k], at["D", str(26 - int(k[1])), r, "C1'"]) for k in at if k[0] == "C" and k[3] == "C1'" for r in ("DA", "DC", "DG", "DT") if ("D", str(26 - int(k[1])), r, "C1'") in at]
    mid = [tuple((a + b) / 2 for a, b in zip(p, q)) for p, q in pairs]
    way = [sum(q[k] for q in mid[5:]) / len(mid[5:]) - sum(q[k] for q in mid[:5]) / 5 for k in range(3)]
    tilt = math.degrees(math.acos(abs(way[2]) / math.hypot(*way)))
    print(f"{len(pairs)} pairs of DNA; their thread leans by {tilt:.0f} degrees")
    if len(pairs) != 10 or not 18 < tilt < 26:
        fault("the thread is not that of the entry")


def entry(out, name):
    at = {}
    with open(os.path.join(out, name), encoding="utf-8") as f:
        for row in f:
            if row[:6] in ("ATOM  ", "HETATM") and row[16] in " A":
                at.setdefault((row[21], row[22:26].strip(), row[17:20].strip(), row[12:16].strip()), tuple(float(row[k:k + 8]) for k in (30, 38, 46)))
    return at


def compare(out):
    small = {k[1:]: v for k, v in entry(out, "2FMS.pdb").items() if k[0] in "AP"}
    small = {(k[1], k[0], k[2]): v for k, v in small.items()}
    for name, mine, theirs in (("pocket.csv", pocket(), small), ("ring.csv", ring(), entry(out, "3BEP.pdb"))):
        keys = sorted(mine)
        keys = keys if len(keys) < 200 else keys[::7]
        worst = max(abs(math.dist(mine[a], mine[b]) - math.dist(theirs[a], theirs[b])) for a, b in itertools.combinations(keys, 2))
        print(f"{name}: largest difference of a distance {worst:.3f} angstrom")
        if worst > 0.03:
            fault(f"{name} does not have the distances of the entry")
    at = entry(out, "1KLN.pdb")
    far = math.dist(at["A", "882", "ASP", "CG"], at["A", "424", "ASP", "CG"])
    print(f"1KLN: from the place that adds to the place that cuts {far:.1f} angstrom")
    if not 28 < far < 32:
        fault("the two places of 1KLN are not 30 angstroms apart")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name in FILES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
                f.write(page.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that we read")
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
