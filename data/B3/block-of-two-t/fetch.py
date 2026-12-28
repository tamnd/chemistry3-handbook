"""Places of 70 atoms of the double helix 1TTD, with a block of two T, turned upright.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare all distances with the table
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/view/1TTD.pdb"
LETTERS = "GCACGAATTAAG" + "CTTAATTCGTGC"
RING = ("N1", "C2", "N3", "C4", "C5", "C6")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def places():
    with open(os.path.join(HERE, "extract", "places.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows, {(r["strand"], int(r["number"]), r["atom"]): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in rows}


def across(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def plane(at, strand, number):
    """The direction that stands upright on N1, C2, N3 and C4: the cross product of the two diagonals. These four atoms stay nearly flat in the block too."""
    p = [at[strand, number, n] for n in RING[:4]]
    n = across([a - b for a, b in zip(p[2], p[0])], [a - b for a, b in zip(p[3], p[1])])
    size = math.sqrt(sum(v * v for v in n))
    return [v / size for v in n]


def tilt(at, strand, a, b):
    """The angle between the planes of two letters, in degrees."""
    return math.degrees(math.acos(min(1.0, abs(sum(u * v for u, v in zip(plane(at, strand, a), plane(at, strand, b)))))))


def check():
    rows, at = places()
    if "".join(r["base"] for r in rows if r["atom"] == "C1'") != LETTERS:
        fault("the letters are not those of the entry")
    if len(rows) != 70 or len(at) != 70:
        fault("the table does not have 70 atoms")
    block, sound = tilt(at, "A", 8, 9), tilt(at, "B", 6, 7)
    near, far = math.dist(at["A", 8, "C5"], at["A", 9, "C5"]), math.dist(at["B", 6, "C5"], at["B", 7, "C5"])
    if not (26 < block < 30 and 8 < sound < 12):
        fault("the planes do not stand as the text says")
    if not (near < 1.8 and math.dist(at["A", 8, "C6"], at["A", 9, "C6"]) < 1.8 and far > 3.8):
        fault("the block is not tied, or the sound neighbours are")
    print(f"70 atoms; the planes of the block at {block:.0f} degrees, those of two sound neighbours at {sound:.0f}; C5 to C5 {far:.1f} angstrom in the sound ones")


def compare(out):
    entry = {}
    with open(os.path.join(out, "1TTD.pdb"), encoding="utf-8") as f:
        for row in f:
            if row.startswith(("ATOM", "HETATM")):
                entry[row[21], int(row[22:26]), row[12:16].strip()] = tuple(float(row[k:k + 8]) for k in (30, 38, 46))
    second = {"P": "PB", "C1'": "C1R"}                       # the names of the second T of the block; the entry calls the whole block unit 9

    def there(k):
        strand, number, atom = k
        if strand == "A" and number in (8, 9):
            return entry["A", 9, atom if number == 8 else second.get(atom, atom + "T")]
        return entry[k]

    at = places()[1]
    keys = sorted(at)
    worst = max(abs(math.dist(at[a], at[b]) - math.dist(there(a), there(b))) for a in keys for b in keys)
    print(f"largest difference of a distance: {worst:.3f} angstrom")
    if worst > 0.02:
        fault("the table does not have the distances of the entry")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, "1TTD.pdb")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["1TTD.pdb"]:
            fault("1TTD.pdb is not the file that we read")
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
