#!/usr/bin/env python3
"""The backbone of ubiquitin, from the entry 1UBQ of the Protein Data Bank: the places of its atoms, the two angles of each residue, and the numbers of Volume B1, Chapters 4
and 5.

usage:
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare it with extract/
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URLS = {"1UBQ.pdb": "https://files.rcsb.org/download/1UBQ.pdb"}
KEPT = ("N", "CA", "C", "O", "CB")
SEQUENCE = "MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG"
OILY = "AVLIMFWP"
POSITIVE = [10, 35, 46, 47, 60, 64, 75]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def dihedral(a, b, c, d):
    u, v, w = ([q - p for p, q in zip(*pair)] for pair in ((a, b), (b, c), (c, d)))
    cross = lambda p, q: (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
    dot = lambda p, q: sum(x * y for x, y in zip(p, q))
    m, n = cross(u, v), cross(v, w)
    return math.degrees(math.atan2(math.sqrt(dot(v, v)) * dot(u, n), dot(m, n)))


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def say(what, value, printed, step):
    print(f"{what}: {value:.3f}")
    if abs(value - printed) > step / 2 + 1e-9:
        fault(f"{what}: the chapter prints {printed}")


def check():
    rows = read("backbone.csv")
    at = {(int(r["residue"]), r["atom"]): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in rows}
    if "".join(next(r["letter"] for r in rows if int(r["residue"]) == n) for n in range(1, 77)) != SEQUENCE:
        fault("the letters are not those of ubiquitin")
    angles = {int(r["residue"]): (int(r["phi_deg"]), int(r["psi_deg"])) for r in read("angles.csv")}
    if list(angles) != list(range(2, 76)):
        fault("the table of angles does not go from 2 to 75")
    for n, (phi, psi) in angles.items():
        new = (dihedral(at[n - 1, "C"], at[n, "N"], at[n, "CA"], at[n, "C"]), dihedral(at[n, "N"], at[n, "CA"], at[n, "C"], at[n + 1, "N"]))
        if abs(new[0] - phi) > 0.5001 or abs(new[1] - psi) > 0.5001:
            fault(f"residue {n}: the places give {new[0]:.1f} and {new[1]:.1f}")
    if [n for n, (phi, _) in angles.items() if phi > 0] != POSITIVE:
        fault("the residues with a positive angle are not those of the chapter")
    links = range(1, 76)
    say("C to N, mean", mean(math.dist(at[n, "C"], at[n + 1, "N"]) for n in links), 1.319, 0.001)
    say("N to CA, mean", mean(math.dist(at[n, "N"], at[n, "CA"]) for n in range(1, 77)), 1.473, 0.001)
    say("CA to C, mean", mean(math.dist(at[n, "CA"], at[n, "C"]) for n in range(1, 77)), 1.522, 0.001)
    say("C to O, mean", mean(math.dist(at[n, "C"], at[n, "O"]) for n in range(1, 77)), 1.245, 0.001)
    twist = [180 - abs(dihedral(at[n, "CA"], at[n, "C"], at[n + 1, "N"], at[n + 1, "CA"])) for n in links]
    say("twist of a link, mean", mean(twist), 2.4, 0.1)
    say("twist of a link, largest", max(twist), 7.9, 0.1)
    say("CA to CA, neighbours", mean(math.dist(at[n, "CA"], at[n + 1, "CA"]) for n in links), 3.81, 0.01)
    say("first CA to last CA", math.dist(at[1, "CA"], at[76, "CA"]), 37, 1)
    say("helix 24 to 33, phi", mean(angles[n][0] for n in range(24, 34)), -65, 1)
    say("helix 24 to 33, psi", mean(angles[n][1] for n in range(24, 34)), -40, 1)
    bonds = [math.dist(at[n, "O"], at[n + 4, "N"]) for n in range(23, 31)]
    say("O to N of the fourth one after it, shortest", min(bonds), 2.87, 0.01)
    say("O to N of the fourth one after it, longest", max(bonds), 3.09, 0.01)
    middle(at)


def middle(at):
    """The seventeen side chains next to the middle of the molecule (Chapter 5)."""
    near = sorted(read("residues.csv"), key=lambda r: float(r["to_middle_A"]))[:17]
    letters = [SEQUENCE[int(r["residue"]) - 1] for r in near]
    say("oily ones of the 17 in the middle", sum(k in OILY for k in letters), 15, 1)
    say("oily ones of all 76", sum(k in OILY for k in SEQUENCE), 28, 1)
    side = {(int(r["residue"]), r["atom"]): tuple(float(r[k]) for k in ("x_A", "y_A", "z_A")) for r in read("side-chains.csv")}
    say("Lys 27 to Asp 52", math.dist(side[27, "NZ"], side[52, "OD2"]), 2.9, 0.1)


def compare(out):
    atoms = {}
    with open(os.path.join(out, "1UBQ.pdb"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("ATOM") and line[12:16].strip() in KEPT:
                atoms[line[22:26].strip(), line[12:16].strip()] = (line[17:20].title(), *(line[k:k + 8].strip() for k in (30, 38, 46)))
    rows = read("backbone.csv")
    entry(out)
    if len(rows) != len(atoms):
        fault(f"{len(rows)} rows and {len(atoms)} atoms in the entry")
    for r in rows:
        if atoms[r["residue"], r["atom"]] != (r["name"], r["x_A"], r["y_A"], r["z_A"]):
            fault(f"residue {r['residue']} {r['atom']}: not the numbers of the entry")


def entry(out):
    """The other two tables against the entry: the side chains as they are, the distances and the mean B computed again."""
    atoms = []
    with open(os.path.join(out, "1UBQ.pdb"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("ATOM"):
                atoms.append((line[22:26].strip(), line[12:16].strip(), *(line[k:k + 8].strip() for k in (30, 38, 46)), float(line[60:66])))
    places = {a[:2]: a[2:5] for a in atoms}
    for r in read("side-chains.csv"):
        if places[r["residue"], r["atom"]] != (r["x_A"], r["y_A"], r["z_A"]):
            fault(f"residue {r['residue']} {r['atom']}: not the numbers of the entry")
    centre = [mean(float(a[k]) for a in atoms) for k in (2, 3, 4)]
    for r in read("residues.csv"):
        own = [a for a in atoms if a[0] == r["residue"]]
        side = [a for a in own if a[1] not in ("N", "CA", "C", "O", "OXT")] or [a for a in own if a[1] == "CA"]
        far = math.dist([mean(float(a[k]) for a in side) for k in (2, 3, 4)], centre)
        if abs(far - float(r["to_middle_A"])) > 0.0501 or abs(mean(a[5] for a in own) - float(r["mean_B_A2"])) > 0.0501:
            fault(f"residue {r['residue']}: {far:.2f}")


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
