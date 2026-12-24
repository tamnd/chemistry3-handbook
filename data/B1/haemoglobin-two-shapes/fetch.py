"""Fetch the source of the data set haemoglobin-two-shapes and check the numbers.

Three entries of the Protein Data Bank: 2DN2, human haemoglobin without oxygen, and 2DN1, the same with oxygen, both at 1.25 angstrom,
from S.-Y. Park, T. Yokoyama, N. Shibayama, Y. Shiro and J. R. H. Tame, J. Mol. Biol. 360, 690-701 (2006),
doi:10.1016/j.jmb.2006.05.036; and 1MBO, myoglobin of the sperm whale with oxygen at 1.6 angstrom, from S. E. V. Phillips,
J. Mol. Biol. 142, 531-554 (1980), doi:10.1016/0022-2836(80)90262-4. The files of the archive have the licence CC0 1.0.

usage:
  python3 -I fetch.py DIR           download the entries to DIR, take the atoms, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://files.rcsb.org/view/"
ENTRIES = ("1MBO", "2DN1", "2DN2")
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("chains.csv", "near-iron.csv", "contacts.csv")
HEAD = "entry,chain,residue,number,atom,element,x,y,z"
# all atoms of the haem, of the oxygen molecule, and of the side chains round them; A and C are alpha chains, B and D beta chains
NEAR = {("1MBO", "A"): (43, 64, 68, 93, 155, 555),
        ("2DN1", "A"): (58, 87, 142, 143), ("2DN1", "B"): (63, 92, 147, 148),
        ("2DN2", "A"): (58, 87, 142), ("2DN2", "B"): (63, 92, 147), ("2DN2", "C"): (58, 87, 142), ("2DN2", "D"): (63, 92, 147)}
# all atoms of residues that change their neighbours: at the border of the halves, at the ends of the chains and in the gap
CONTACTS = {"A": (1, 38, 40, 41, 42, 44, 94, 126, 141), "B": (1, 82, 94, 97, 99, 102, 143, 146)}
CONTACTS.update({"C": CONTACTS["A"], "D": CONTACTS["B"]})
# the second half of 2DN1 comes from the first by the symmetry of the crystal: x, y, z go to y, x, -z
SECOND = {"C": "A", "D": "B"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, by):
    if abs(got - want) > by:
        fault(f"{what}: {got:.3f}, want {want}")


def atoms(path):
    """The atoms of an entry in the order of the file. Of two places for one atom the one with the higher share, or the first."""
    rows, share = {}, {}
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] not in ("ATOM  ", "HETATM"):
                continue
            key = (line[21], int(line[22:26]), line[17:20].strip(), line[12:16].strip())
            part = float(line[54:60])
            if key not in share or part > share[key]:
                share[key] = part
                rows[key] = (line[76:78].strip().capitalize(), *(line[a:a + 8].strip() for a in (30, 38, 46)))
    return rows


def take(folder):
    """The three files as text."""
    out = {name: [HEAD] for name in FILES}
    for entry in ENTRIES:
        for (chain, number, residue, atom), rest in atoms(os.path.join(folder, entry + ".pdb")).items():
            if residue in ("HOH", "MBN", "SO4"):
                continue
            row = ",".join([entry, chain, residue, str(number), atom, *rest])
            protein = residue not in ("HEM", "OXY")
            if protein and atom == "CA":
                out["chains.csv"].append(row)
            if number in NEAR.get((entry, chain), ()):
                out["near-iron.csv"].append(row)
            if protein and entry != "1MBO" and number in CONTACTS[chain]:
                out["contacts.csv"].append(row)
    return {name: "\n".join(rows) + "\n" for name, rows in out.items()}


def read(name):
    """The places as {(entry, chain, number, atom): (x, y, z)}, with the second half of 2DN1 put in."""
    at = {}
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            at[r["entry"], r["chain"], int(r["number"]), r["atom"]] = tuple(float(r[k]) for k in "xyz")
    for new, old in SECOND.items():
        for (entry, chain, number, atom), (x, y, z) in list(at.items()):
            if entry == "2DN1" and chain == old:
                at[entry, new, number, atom] = (y, x, -z)
    return at


def minus(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def across(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def out_of_plane(iron, ring, histidine):
    """How far the iron stands from the plane of the four nitrogen atoms, to the side of the histidine. The plane goes through the
    middle of the four and is at right angles to the product of the two diagonals, which is the best plane for four points."""
    middle = tuple(sum(p[k] for p in ring) / 4 for k in range(3))
    n = across(minus(ring[2], ring[0]), minus(ring[3], ring[1]))
    size = math.sqrt(dot(n, n))
    d = dot(minus(iron, middle), n) / size
    return d if dot(minus(histidine, middle), n) > 0 else -d


# entry, chain, haem, its histidine, the histidine on the side of the oxygen, oxygen: out of plane, iron to histidine, iron to oxygen, O to O
IRON = [("1MBO", "A", 155, 93, 64, 555, 0.19, 2.07, 1.83, 1.22),
        ("2DN1", "A", 142, 87, 58, 143, 0.05, 2.07, 1.82, 1.23), ("2DN1", "B", 147, 92, 63, 148, -0.03, 2.06, 1.78, 1.41),
        ("2DN2", "A", 142, 87, 58, None, 0.39, 2.20, None, None), ("2DN2", "B", 147, 92, 63, None, 0.35, 2.19, None, None),
        ("2DN2", "C", 142, 87, 58, None, 0.31, 2.21, None, None), ("2DN2", "D", 147, 92, 63, None, 0.32, 2.16, None, None)]
HAEM = {"A": 142, "B": 147, "C": 142, "D": 147}
# from iron to iron: without oxygen, with oxygen
APART = {"AB": (36.4, 34.8), "AC": (34.1, 34.1), "AD": (24.3, 25.5), "BC": (24.2, 25.5), "BD": (39.5, 34.9), "CD": (36.3, 34.8)}
# two atoms: without oxygen, with oxygen
PAIRS = {(("B", 99, "OD1"), ("C", 42, "OH")): (2.5, 8.0), (("B", 97, "CA"), ("C", 41, "CA")): (4.6, 7.5),
         (("B", 97, "CA"), ("C", 38, "CA")): (8.8, 5.1), (("B", 143, "NE2"), ("D", 143, "NE2")): (15.1, 10.1),
         (("B", 146, "NE2"), ("B", 94, "OD1")): (2.6, 12.3), (("B", 146, "OXT"), ("C", 40, "NZ")): (2.6, 17.5)}


def check():
    chains, iron, contacts = read("chains.csv"), read("near-iron.csv"), read("contacts.csv")
    for entry, chain, want in (("1MBO", "A", 153), ("2DN1", "A", 141), ("2DN1", "B", 146), ("2DN2", "A", 141), ("2DN2", "B", 146),
                               ("2DN2", "C", 141), ("2DN2", "D", 146)):
        places = {n: p for (e, c, n, _), p in chains.items() if (e, c) == (entry, chain)}
        if len(places) < want - 1:
            fault(f"{entry} chain {chain} has {len(places)} residues, want {want} or one less")
        steps = [math.dist(places[n], places[n + 1]) for n in places if n + 1 in places]
        if any(abs(d - 3.8) > 0.2 for d in steps):
            fault(f"{entry} chain {chain}: two neighbours are not 3.8 angstrom apart")
    for entry, chain, haem, his, _, oxygen, plane, bond, bound, pair in IRON:
        at = {(n, a): p for (e, c, n, a), p in iron.items() if (e, c) == (entry, chain)}
        fe, ring = at[haem, "FE"], [at[haem, a] for a in ("NA", "NB", "NC", "ND")]
        near(f"{entry} {chain} iron out of the plane", out_of_plane(fe, ring, at[his, "NE2"]), plane, 0.006)
        near(f"{entry} {chain} iron to histidine", math.dist(fe, at[his, "NE2"]), bond, 0.006)
        if oxygen:
            near(f"{entry} {chain} iron to oxygen", math.dist(fe, at[oxygen, "O1"]), bound, 0.006)
            near(f"{entry} {chain} oxygen to oxygen", math.dist(at[oxygen, "O1"], at[oxygen, "O2"]), pair, 0.006)
    for (a, b), want in APART.items():
        for entry, d in zip(("2DN2", "2DN1"), want, strict=True):
            near(f"{entry} iron {a} to iron {b}", math.dist(iron[entry, a, HAEM[a], "FE"], iron[entry, b, HAEM[b], "FE"]), d, 0.06)
    for (a, b), want in PAIRS.items():
        for entry, d in zip(("2DN2", "2DN1"), want, strict=True):
            near(f"{entry} {a} to {b}", math.dist(contacts[entry, *a], contacts[entry, *b]), d, 0.06)
    print(f"{len(chains)} residues, {len(IRON)} irons, {len(APART)} distances of irons and {len(PAIRS)} pairs in two shapes: "
          + ("good" if not faults else "not good"))


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for entry in ENTRIES:
        path = os.path.join(out, entry + ".pdb")
        if not os.path.exists(path):
            request = urllib.request.Request(URL + entry + ".pdb", headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if got != want.get(entry + ".pdb"):
            print(f"note: {entry}.pdb is not the file of 2026-12-24; the atoms count")
    for name, text in take(out).items():
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the entries have")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
