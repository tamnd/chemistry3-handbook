"""The way of the DNA round the nucleosome 1KX5, turned upright.

usage:
  python3 -I fetch.py --check   check the tables, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare distances with the tables
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/1KX5.pdb"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def place(row):
    return tuple(float(row[k]) for k in ("x_nm", "y_nm", "z_nm"))


def check():
    atoms = {(r["strand"], int(r["number"])): place(r) for r in table("phosphorus.csv")}
    if len(atoms) != 292:
        fault("there are not 292 phosphorus atoms")
    pairs = [place(r) for r in table("pairs.csv")]
    if len(pairs) != 147:
        fault("there are not 147 pairs")
    protein = table("protein.csv")
    if len(protein) != 974 or len({r["chain"] for r in protein}) != 8:
        fault("the protein does not have 974 places in eight chains")
    plus = sum(r["amino_acid"] in ("Lys", "Arg") for r in protein)
    if plus != 220:
        fault("there are not 220 lysines and arginines")
    from_axis = [math.hypot(x, y) for x, y, _ in pairs]
    radius = sum(from_axis) / len(from_axis)
    if not 4.1 < radius < 4.3:
        fault("the pairs do not lie 4.2 nm from the axis")
    angles = [math.atan2(y, x) for x, y, _ in pairs]
    turned = sum((b - a + math.pi) % (2 * math.pi) - math.pi for a, b in itertools.pairwise(angles)) / (2 * math.pi)
    if not -1.9 < turned < -1.75:
        fault("the DNA does not go round to the left by 1.8 turns")
    out = [math.hypot(*atoms["I", n][:2]) for n in range(-72, 74)]
    tops = sum(out[i - 1] < out[i] >= out[i + 1] for i in range(1, len(out) - 1))
    if tops != 14:
        fault("the strand does not come to the outer side 14 times")
    print(f"292 phosphorus atoms, 147 pairs, 974 places of protein with {plus} plus; radius {radius:.2f} nm, {turned:.2f} turns, {tops} times outside")


def compare(out):
    entry = {}
    with open(os.path.join(out, "1KX5.pdb"), encoding="utf-8") as f:
        for row in f:
            if row.startswith("ATOM") and row[16] in " A" and row[12:16].strip() in ("P", "CA"):
                entry[row[21], int(row[22:26])] = tuple(float(row[k : k + 8]) / 10 for k in (30, 38, 46))
    at = {(r["strand"], int(r["number"])): place(r) for r in table("phosphorus.csv")}
    at.update({(r["chain"], int(r["number"])): place(r) for r in table("protein.csv")})
    keys = sorted(at)[::7]
    worst = max(abs(math.dist(at[a], at[b]) - math.dist(entry[a], entry[b])) for a in keys for b in keys)
    print(f"largest difference of a distance: {worst:.4f} nm")
    if worst > 0.002:
        fault("the tables do not have the distances of the entry")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, "1KX5.pdb")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["1KX5.pdb"]:
            fault("1KX5.pdb is not the file that we read")
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
