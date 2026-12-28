"""The path of the transfer RNA for phenylalanine of yeast, from the entry 1EHZ.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compare the distances with the table
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/1EHZ.cif"
RING = ("N1", "C2", "N3", "C4", "C5", "C6")
LETTERS = "GCGGAUUUAGCUCAGUUGGGAGAGCGCCAGACUGAAGAUCUGGAGGUCCUGUGUUCGAUCCACAGAAUUCGCACCA"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "path.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows, {(int(r["number"]), r["atom"]): tuple(float(r[a + "_A"]) for a in "xyz") for r in rows}


def entry(path):
    names, out = [], {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif names and line.startswith(("ATOM", "HETATM")):
                r = dict(zip(names, (w.strip('"') for w in line.split())))
                if int(r["auth_seq_id"]) <= 76 and r["auth_comp_id"] not in ("HOH", "MG", "MN"):
                    out[int(r["auth_seq_id"]), r["auth_atom_id"]] = tuple(float(r["Cartn_" + k]) for k in "xyz")
            elif out:
                break
    for n in (34, 35, 36):
        out[n, "ring"] = tuple(sum(out[n, a][k] for a in RING) / 6 for k in range(3))
    return out


def check():
    rows, places = table()
    if "".join(r["unit"] for r in rows if r["atom"] == "P") != LETTERS or len(places) != 80:
        fault("the table does not have the 76 units and the four other places")
    way = [math.dist(places[n, "ring"], places[76, "O3'"]) / 10 for n in (34, 35, 36)]
    if not 6.8 < min(way) < max(way) < 7.6:
        fault("the way from the word to the load is not about 7 nm")
    steps = [math.dist(places[n, "P"], places[n + 1, "P"]) for n in range(1, 76)]
    print(f"76 units, {sum(bool(r['changed']) for r in rows if r['atom'] == 'P')} of them changed; from the word to the load {way[0]:.1f}, {way[1]:.1f} and {way[2]:.1f} nm; from phosphorus to phosphorus {min(steps):.1f} to {max(steps):.1f} angstrom")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, "1EHZ.cif")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["1EHZ.cif"]:
            fault("1EHZ.cif is not the file that we read")
    here, there = table()[1], entry(path)
    worst = max(abs(math.dist(here[p], here[q]) - math.dist(there[p], there[q])) for p in here for q in here)
    print(f"largest difference of a distance {worst:.3f} angstrom")
    if worst > 0.03:
        fault("the table does not have the distances of the entry")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
