"""Three machines of the respiratory chain from the Protein Data Bank (entries 1HRC, 6ZK9 and 1V54): make the tables of extract/ and
measure the distances that the book uses.

usage:
  python3 -I fetch.py DIR           download the entries to DIR, make the tables again and compare them with those of extract/
  python3 -I fetch.py --write DIR   the same, and write the tables
  python3 -I fetch.py --check       check the numbers only, without the network
"""

import csv
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/pdbe/entry-files/download/"
HEAD = ("unit", "chain", "place", "atom", "element", "x", "y", "z")
SIDE = (14, 17, 18, 80)                                       # the amino acids of cytochrome c that hold the haem
RINGS = {"N1", "C2", "O2", "N3", "C4", "O4", "C4A", "N5", "C5A", "C6", "C7", "C7M", "C8", "C8M", "C9", "C9A", "N10", "C10"}      # of the flavin
ROAD = (("FMN", 502), ("SF4", 501), ("FES", 803), ("SF4", 802), ("SF4", 801), ("SF4", 403), ("SF4", 402), ("SF4", 201))
ASIDE = ("FES", 300)
HOPS = (5.8, 10.7, 10.2, 8.3, 13.3, 9.1, 10.2)                # from edge to edge in angstrom, as the book prints them

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def atoms(path):
    names = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif line.startswith(("ATOM", "HETATM")):
                a = dict(zip(names, line.split()))
                if a["label_alt_id"] in (".", "A"):
                    yield (a["auth_comp_id"], a["auth_asym_id"], int(a["auth_seq_id"]), a["label_atom_id"].strip('"'), a["type_symbol"].capitalize(),
                           a["Cartn_x"], a["Cartn_y"], a["Cartn_z"])


def tables(folder):
    """The five tables as text."""
    small, arm, oxidase = (list(atoms(os.path.join(folder, k + ".cif"))) for k in ("1hrc", "6zk9", "1v54"))
    parts = {
        "cytochrome-c.csv": [r for r in small if r[0] == "HEC" or (r[2] in SIDE and r[0] != "HOH")],
        "cytochrome-c-chain.csv": [r for r in small if r[3] == "CA"],
        "clusters.csv": [r for r in arm if r[0] in ("SF4", "FES") or (r[0] == "FMN" and r[3] in RINGS)],
        "arm-chain.csv": [r for r in arm if r[3] == "CA"],
        "metals.csv": [r for r in oxidase if r[4] in ("Fe", "Cu") and r[1] in ("A", "B")],
    }
    out = {}
    for name, rows in parts.items():
        text = io.StringIO()
        w = csv.writer(text, lineterminator="\n")
        w.writerow(HEAD)
        w.writerows(rows)
        out[name] = text.getvalue()
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [(r["unit"], r["chain"], int(r["place"]), r["atom"], r["element"], tuple(float(r[k]) for k in "xyz")) for r in csv.DictReader(f)]


def same(words, got, book, slack):
    print(f"{words}: {got:.2f}")
    if abs(got - book) > slack:
        fault(f"the book says {book}")


def check():
    small, chain, arm, metals = read("cytochrome-c.csv"), read("cytochrome-c-chain.csv"), read("clusters.csv"), read("metals.csv")
    if (len(chain), sum(r[0] == "HEC" for r in small)) != (104, 43):
        fault("the book says 104 amino acids and 43 atoms of the haem")
    iron = next(r[5] for r in small if r[4] == "Fe")
    for unit, name, far in ((("HIS", 18), "NE2", 2.04), (("MET", 80), "SD", 2.32)):
        same(f"iron to {unit[0]} {unit[1]}", math.dist(iron, next(r[5] for r in small if (r[0], r[2]) == unit and r[3] == name)), far, 0.006)
    group = {k: [r[5] for r in arm if (r[0], r[2]) == k] for k in {(r[0], r[2]) for r in arm}}
    if sorted(group) != sorted((*ROAD, ASIDE)):
        fault("the book says one flavin and eight clusters")
    for a, b, far in zip(ROAD, ROAD[1:], HOPS):
        same(f"{a[0]} {a[1]} to {b[0]} {b[1]}, edge to edge", min(math.dist(p, q) for p in group[a] for q in group[b]), far, 0.06)
    same("the flavin to the cluster aside", min(math.dist(p, q) for p in group[ROAD[0]] for q in group[ASIDE]), 11.8, 0.06)
    fe = {r[2]: r[5] for r in metals if r[4] == "Fe" and r[1] == "A"}
    cu = {(r[1], r[3]): r[5] for r in metals if r[4] == "Cu"}
    b = next(p for (c, _), p in cu.items() if c == "A")
    a3 = min(fe, key=lambda k: math.dist(fe[k], b))
    a = next(k for k in fe if k != a3)
    pair = [p for (c, _), p in cu.items() if c == "B"]
    same("iron of the last haem to the copper beside it", math.dist(fe[a3], b), 4.99, 0.006)
    same("iron to iron of the two haems", math.dist(fe[a], fe[a3]), 13.3, 0.06)
    same("the nearer of the two coppers to the iron of the first haem", min(math.dist(p, fe[a]) for p in pair), 19.5, 0.06)


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        for k in ("1hrc", "6zk9", "1v54"):
            path = os.path.join(args[0], k + ".cif")
            if not os.path.exists(path):
                request = urllib.request.Request(URL + k + ".cif", headers={"User-Agent": "textbook-check/1.0"})
                with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                    f.write(r.read())
        for name, text in tables(args[0]).items():
            mine = os.path.join(HERE, "extract", name)
            if write:
                with open(mine, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
            with open(mine, encoding="utf-8", newline="") as f:
                if f.read() != text:
                    fault(f"{name} is not what the entries give")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
