"""Places of two introns with a branch: 4R0D, a group II intron, and the heart of 5LJ3, a spliceosome of yeast after the first step.

usage:
  python3 -I fetch.py --check   check the two tables, without the network
  python3 -I fetch.py FOLDER    get the two entries into FOLDER, check their sums, and compare the distances with the tables
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/"
NEAR = 40.0                              # angstroms from the middle of the two ions, in the table of 5LJ3
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return {(r["chain"], int(r["number"]), r["atom"]): (float(r["x_A"]), float(r["y_A"]), float(r["z_A"])) for r in csv.DictReader(f)}


def entry(path):
    """All atoms of an entry in the mmCIF form: (chain, number, atom) -> (place, name of the unit)."""
    names, out = [], {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif names and line.startswith(("ATOM", "HETATM")):
                r = dict(zip(names, (w.strip('"') for w in line.split())))
                if r["auth_comp_id"] != "HOH":
                    out[r["auth_asym_id"], int(r["auth_seq_id"]), r["auth_atom_id"]] = (tuple(float(r["Cartn_" + k]) for k in "xyz"), r["auth_comp_id"])
            elif out:
                break
    return out


def check():
    a, b = table("lariat"), table("heart")
    phosphorus = sum(k[2] == "P" for k in a)
    branch = math.dist(a["A", 1, "P"], a["A", 615, "O2'"])
    ions = math.dist(a["A", 741, "MG"], a["A", 742, "MG"])
    if phosphorus != 631 or not 1.45 < branch < 1.7 or not 3.4 < ions < 4.2:
        fault("the table of 4R0D does not have 631 phosphorus atoms, the branch and the two ions")
    print(f"4R0D: {phosphorus} phosphorus atoms; branch from P of unit 1 to O2' of unit 615 {branch:.2f} angstrom; two ions {ions:.2f} apart")
    branch = math.dist(b["I", 1, "P"], b["I", 70, "O2'"])
    ions = math.dist(b["E", 1001, "MG"], b["V", 201, "MG"])
    kinds = [sum(k[2] == atom for k in b) for atom in ("P", "CA")]
    if not 1.45 < branch < 1.8 or not 4.0 < ions < 5.0 or kinds != [131, 953]:
        fault("the table of 5LJ3 does not have the branch, the two ions, 131 phosphorus atoms and 953 of protein")
    print(f"5LJ3: {kinds[0]} phosphorus atoms and {kinds[1]} carbon atoms of protein; branch from P of unit 1 to O2' of unit 70 {branch:.2f}; two ions {ions:.2f} apart")


def compare(out):
    for name, code in (("lariat", "4R0D"), ("heart", "5LJ3")):
        here, there = table(name), entry(os.path.join(out, code + ".cif"))
        keys = sorted(here)
        some = keys[:: max(1, len(keys) // 60)]
        worst = max(abs(math.dist(here[p], here[q]) - math.dist(there[p][0], there[q][0])) for p in some for q in keys)
        print(f"{code}: largest difference of a distance {worst:.3f} angstrom")
        if worst > 0.03:
            fault(f"the table of {code} does not have the distances of the entry")
    ions = [there[k][0] for k in (("E", 1001, "MG"), ("V", 201, "MG"))]
    rna = {"A", "C", "G", "U"}
    for what, test in (("an atom of RNA", lambda unit: unit in rna), ("an atom of protein", lambda unit: unit not in rna and len(unit) == 3)):
        print(f"5LJ3: {what} is {min(math.dist(p, i) for (p, unit) in there.values() if test(unit) for i in ions):.1f} angstrom from an ion")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name in ("4R0D.cif", "5LJ3.cif"):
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
