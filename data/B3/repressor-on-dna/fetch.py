"""The repressor of the milk sugar genes on DNA: places from the entry 1EFA of the Protein Data Bank.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the file again into FOLDER, make the table a second time and compare
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://files.rcsb.org/download/1EFA.pdb"
SUGAR = {"A": 901, "B": 902}               # our numbers for the small molecule in each half
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read():
    with open(os.path.join(HERE, "extract", "places.csv"), newline="", encoding="utf-8") as f:
        return {(r["chain"], int(r["number"]), r["atom"]): (float(r["x_A"]), float(r["y_A"]), float(r["z_A"])) for r in csv.DictReader(f)}


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def mean(points):
    return tuple(sum(p[k] for p in points) / len(points) for k in range(3))


def unit(a):
    size = math.sqrt(dot(a, a))
    return tuple(p / size for p in a)


def minus(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def check():
    at = read()
    count = {c: sum(1 for k in at if k[0] == c and k[2] in ("CA", "C1'")) for c in "ABDE"}
    if count != {"A": 328, "B": 330, "D": 17, "E": 17}:
        fault(f"the chains have the counts {count}")
    for n in range(5, 22):
        if 23 - n in range(2, 19) and not 9.5 < math.dist(at["D", n, "C1'"], at["E", 23 - n, "C1'"]) < 11.7:
            fault(f"the pair of unit {n} is not one pair wide")
    middle = mean([v for k, v in at.items() if k[0] in "DE" and k[2] == "C1'"])
    if max(abs(p) for p in middle) > 1.5:
        fault("the middle of the DNA is not at zero")
    pocket = mean([at[c, n, "sugar"] for c, n in SUGAR.items()])
    print(f"{len(at)} places; the pockets are {pocket[1]:.1f} angstrom above the axis of the DNA")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "1EFA.pdb")
    if not os.path.exists(path):
        request = urllib.request.Request(SITE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    with open(path, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != want["1EFA.pdb"]:
        fault("1EFA.pdb is not the file that we read")
    at, small = {}, {"A": [], "B": []}
    for line in raw.decode("ascii").splitlines():
        if line[:6] not in ("ATOM  ", "HETATM"):
            continue
        spot, chain = tuple(float(line[k:k + 8]) for k in (30, 38, 46)), line[21]
        number, atom = int(line[22:26]), line[12:16].strip()
        if line[:4] == "ATOM" and ((chain in "AB" and atom == "CA") or (chain in "DE" and atom in ("P", "C1'"))):
            at.setdefault((chain, number, atom), spot)
        elif line[17:20] == "NPF" and chain in small:
            small[chain].append(spot)
    for c, n in SUGAR.items():
        at[c, n, "sugar"] = mean(small[c])
    pairs = [mean([at["D", n, "C1'"], at["E", 23 - n, "C1'"]]) for n in range(5, 22) if ("E", 23 - n, "C1'") in at]
    zero, along = mean(pairs), unit(minus(pairs[-1], pairs[0]))
    up = minus(mean([v for k, v in at.items() if k[0] in "AB" and k[2] == "CA"]), zero)
    up = unit(minus(up, tuple(dot(up, along) * p for p in along)))
    side = (along[1] * up[2] - along[2] * up[1], along[2] * up[0] - along[0] * up[2], along[0] * up[1] - along[1] * up[0])
    table = read()
    if set(table) != set(at):
        fault("the table has other places than the file")
    for k, v in at.items():
        new = [dot(axis, minus(v, zero)) for axis in (along, up, side)]
        if k in table and max(abs(p - q) for p, q in zip(new, table[k], strict=True)) > 0.0051:
            fault(f"the place {k} is another one")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
