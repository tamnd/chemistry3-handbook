"""Places of 70 atoms of the double helix 1BNA, turned upright.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare all distances with the table
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/view/1BNA.pdb"
LETTERS = "CGCGAATTCGCG"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def places():
    with open(os.path.join(HERE, "extract", "places.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows, {(r["strand"], int(r["number"]), r["atom"]): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in rows}


def check():
    rows, at = places()
    if "".join(r["base"] for r in rows if r["atom"] == "C1'") != LETTERS * 2:
        fault("the letters are not those of the entry")
    if len(rows) != 70 or len(at) != 70:
        fault("the table does not have 70 atoms")
    wide = [math.dist(at["A", n, "C1'"], at["B", 25 - n, "C1'"]) for n in range(1, 13)]
    if not all(10.2 < w < 10.95 for w in wide):
        fault("a pair is too wide or too narrow")
    high, turn = [], []
    for n in range(1, 13):
        p, q = at["A", n, "C1'"], at["B", 25 - n, "C1'"]
        high.append((p[2] + q[2]) / 2)
        turn.append(math.degrees(math.atan2(p[1] - q[1], p[0] - q[0])))
    steps = [(b - a) % 360 for a, b in itertools.pairwise(turn)]
    rise = (high[-1] - high[0]) / 11
    if not 3.3 < rise < 3.4:
        fault("the rise of a step is not 3.3 to 3.4 angstrom")
    if not all(20 < s < 50 for s in steps):
        fault("a step does not turn to the right by 20 to 50 degrees")
    print(f"70 atoms; pairs {min(wide):.2f} to {max(wide):.2f} angstrom wide; rise {rise:.2f} angstrom, turn {sum(steps) / 11:.1f} degrees for a step")


def compare(out):
    with open(os.path.join(out, "1BNA.pdb"), encoding="utf-8") as f:
        entry = {(row[21], int(row[22:26]), row[12:16].strip()): tuple(float(row[k:k + 8]) for k in (30, 38, 46)) for row in f if row.startswith("ATOM")}
    at = places()[1]
    keys = sorted(at)
    worst = max(abs(math.dist(at[a], at[b]) - math.dist(entry[a], entry[b])) for a in keys for b in keys)
    print(f"largest difference of a distance: {worst:.3f} angstrom")
    if worst > 0.02:
        fault("the table does not have the distances of the entry")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, "1BNA.pdb")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["1BNA.pdb"]:
            fault("1BNA.pdb is not the file that we read")
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
