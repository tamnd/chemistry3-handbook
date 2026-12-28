"""The enzyme that cuts GAATTC, on its word, and the hormone insulin: places from the entries 1ERI and 4INS of the Protein Data Bank.

usage:
  python3 -I fetch.py --check   check the tables, without the network
  python3 -I fetch.py FOLDER    get the files into FOLDER if they are not there, make the tables a second time and compare
  python3 -I fetch.py --write FOLDER    make the tables from the files in FOLDER
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://files.rcsb.org/download/"
HEAD = ["chain", "number", "unit", "atom", "x_A", "y_A", "z_A"]
BRIDGES = ((("A", 6), ("A", 11)), (("A", 7), ("B", 7)), (("A", 20), ("B", 19)))
FINGER = (("ND2", 6, "N7"), ("OD1", 6, "N6"), ("OD1", 7, "N6"))      # atom of Asn141, unit of the DNA, atom of that unit
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return {(r["chain"], int(r["number"]), r["atom"]): (r["unit"], tuple(float(r[k]) for k in HEAD[4:])) for r in csv.DictReader(f)}


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def unit(a):
    size = math.sqrt(dot(a, a))
    return tuple(p / size for p in a)


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def mean(points):
    return tuple(sum(p[k] for p in points) / len(points) for k in range(3))


def minus(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def atoms(raw):
    """The atoms of a file; of two places for one atom the first one is taken."""
    out = {}
    for line in raw.decode("ascii").splitlines():
        if line[:4] == "ATOM":
            key = line[21], int(line[22:26]), line[12:16].strip()
            out.setdefault(key, (line[17:20].strip(), tuple(float(line[k:k + 8]) for k in (30, 38, 46))))
    return out


def twin(p):
    """The second half of 1ERI: half a turn about an axis of the crystal, matrix 2 of REMARK 350."""
    s = math.sqrt(3) / 2
    return -0.5 * p[0] + s * p[1], s * p[0] + 0.5 * p[1], -p[2]


def scissors(raw):
    """The atoms CA of the protein, the atoms P and C1' of the DNA and the atoms of the finger, in both halves (chains A and B, and their twins C and D).
    x runs along the DNA and y from the DNA to the protein, along the axis of the half turn."""
    keep = {}
    for (chain, n, atom), (name, p) in atoms(raw).items():
        if atom == "CA" or (chain == "B" and atom in ("P", "C1'")) or (chain == "A" and n == 141 and atom in ("OD1", "ND2")) or (chain == "B" and n in (6, 7) and atom in ("N6", "N7")):
            keep[chain, n, atom] = name, p
            keep[{"A": "C", "B": "D"}[chain], n, atom] = name, twin(p)
    up = (0.5, math.sqrt(3) / 2, 0.0)
    if dot(up, minus(mean([p for (c, _, a), (_, p) in keep.items() if c in "AC" and a == "CA"]), mean([p for (c, _, a), (_, p) in keep.items() if c in "BD" and a == "C1'"]))) < 0:
        up = tuple(-k for k in up)
    pairs = [mean([keep["B", n, "C1'"][1], keep["D", 15 - n, "C1'"][1]]) for n in range(2, 14)]
    along = minus(pairs[-1], pairs[0])
    along = unit(minus(along, tuple(dot(along, up) * k for k in up)))
    zero = tuple(dot(mean(pairs), up) * k for k in up)
    side = cross(along, up)
    return {k: (name, tuple(dot(a, minus(p, zero)) for a in (along, up, side))) for k, (name, p) in keep.items()}


def insulin(raw):
    """The atoms CA and SG of the chains A and B, with zero in the middle, x along the longest way through the molecule and y towards B1 as seen from it."""
    keep = {k: v for k, v in atoms(raw).items() if k[0] in "AB" and k[2] in ("CA", "SG")}
    ca = [p for (_, _, a), (_, p) in keep.items() if a == "CA"]
    zero = mean(ca)
    p, q = max(itertools.combinations(ca, 2), key=lambda s: math.dist(*s))
    along = unit(minus(q, p))
    up = minus(keep["B", 1, "CA"][1], zero)
    up = unit(minus(up, tuple(dot(up, along) * k for k in along)))
    side = cross(along, up)
    return {k: (name, tuple(dot(a, minus(v, zero)) for a in (along, up, side))) for k, (name, v) in keep.items()}


TABLES = {"scissors.csv": ("1ERI.pdb", scissors), "insulin.csv": ("4INS.pdb", insulin)}


def check():
    at = read("scissors.csv")
    count = [sum(1 for k in at if k[0] == c and k[2] in ("CA", "C1'")) for c in "ABCD"]
    if count != [261, 13, 261, 13]:
        fault(f"the chains of the scissors have the counts {count}")
    for a, n, b in FINGER:
        print(f"Asn141 {a} to {b} of A{n}: {math.dist(at["A", 141, a][1], at["D", n, b][1]):.2f} angstrom")
    if "".join(at["B", n, "C1'"][0][1] for n in range(5, 11)) != "GAATTC":
        fault("the word does not stand in the DNA")
    for (c, n, a), (_, p) in at.items():
        if c in "AB" and math.dist((-p[0], p[1], -p[2]), at[{"A": "C", "B": "D"}[c], n, a][1]) > 0.003:
            fault(f"the twin of {c}{n} {a} is not half a turn away")
    at = read("insulin.csv")
    if [sum(1 for k in at if k[0] == c and k[2] == "CA") for c in "AB"] != [21, 30]:
        fault("insulin has other lengths")
    for (c, n), (d, m) in BRIDGES:
        far = math.dist(at[c, n, "SG"][1], at[d, m, "SG"][1])
        print(f"bridge {c}{n} to {d}{m}: {far:.2f} angstrom")
        if not 1.9 < far < 2.15:
            fault("this is not a bond")


def load(folder, name):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        request = urllib.request.Request(SITE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {n: digest for digest, n in (line.split() for line in f if line.strip())}
    with open(path, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != want[name]:
        fault(f"{name} is not the file that we read")
    return raw


def fetch(folder, write=False):
    os.makedirs(folder, exist_ok=True)
    for table, (name, make) in TABLES.items():
        new = make(load(folder, name))
        if write:
            with open(os.path.join(HERE, "extract", table), "w", newline="", encoding="utf-8") as f:
                out = csv.writer(f, lineterminator="\n")
                out.writerow(HEAD)
                out.writerows([c, n, name, a, *(f"{v + 0.0:.3f}" for v in p)] for (c, n, a), (name, p) in sorted(new.items()))
        old = read(table)
        if set(old) != set(new):
            fault(f"{table} has other places than the file")
        for k, (_, p) in new.items():
            if k in old and max(abs(a - b) for a, b in zip(p, old[k][1], strict=True)) > 0.0006:
                fault(f"{table}: the place {k} is another one")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--write":
        fetch(sys.argv[2], True)
    elif len(sys.argv) != 2:
        sys.exit(__doc__)
    elif sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
