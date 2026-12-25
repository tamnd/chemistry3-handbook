#!/usr/bin/env python3
"""Phosphofructokinase with guests in its two kinds of places (Protein Data Bank, entry 4PFK): make the two tables of extract/ and check the distances of the text.

usage:
  python3 -I fetch.py DIR           download the entry to DIR, make the tables again and compare them with those of extract/
  python3 -I fetch.py --write DIR   the same, and write the tables
  python3 -I fetch.py --check       check the distances only, without the network
"""

import csv
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/pdbe/entry-files/download/pdb4pfk.ent"
HEAD = ("unit", "place", "atom", "element", "x", "y", "z")
GUESTS = (323, 324, 325, 326, 327)
# the four chains of the molecule: the entry gives one, and three turns by half a circle about the axes give the others
CHAINS = ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1))
LENGTH = 319                                    # amino acids of one chain that the entry shows

faults = []


def tables(path):
    rows = []
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] in ("ATOM  ", "HETATM") and line[17:20] != "HOH" and line[16] in " A":
                rows.append(dict(zip(HEAD, (line[17:20].strip().capitalize(), int(line[22:26]), line[12:16].strip(), line[76:78].strip().capitalize(),
                                            line[30:38].strip(), line[38:46].strip(), line[46:54].strip()))))
    parts = {"chain.csv": [r for r in rows if r["atom"] == "CA"], "guests.csv": [r for r in rows if r["place"] in GUESTS]}
    out = {}
    for name, part in parts.items():
        text = io.StringIO()
        w = csv.DictWriter(text, HEAD, lineterminator="\n")
        w.writeheader()
        w.writerows(part)
        out[name] = text.getvalue()
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [(r["unit"], int(r["place"]), r["atom"], tuple(float(r[k]) for k in "xyz")) for r in csv.DictReader(f)]


def turn(chain, point):
    return tuple(a * b for a, b in zip(CHAINS[chain], point))


def middle(points):
    return tuple(sum(c) / len(points) for c in zip(*points))


def check():
    guests, chain = read("guests.csv"), read("chain.csv")
    atoms = {n: [p for _, place, _, p in guests if place == n] for n in GUESTS}
    same = min(math.dist(a, b) for a in atoms[323] for b in atoms[324])
    far = min(math.dist(middle(atoms[323]), turn(k, middle(atoms[326]))) for k in range(4))
    edge = min(math.dist(a, turn(k, b)) for k in range(4) for a in atoms[323] for b in atoms[326])
    sizes = [2 * max(abs(p[k]) for *_, p in chain) for k in range(3)]
    for text, got, want in (("fructose 6-phosphate to the ADP beside it, nearest atoms", same, 6.0), ("middle of a sugar to the middle of the nearest ADP of the second place", far, 23.3),
                            ("the same, nearest atoms", edge, 17.7)):
        print(f"{text}: {got:.1f} Å")
        if abs(got - want) > 0.05:
            faults.append(text)
    print("the molecule between the α carbons:", " x ".join(f"{s:.0f}" for s in sizes), "Å")
    if len(chain) != LENGTH:
        faults.append(f"the chain has {len(chain)} amino acids")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "pdb4pfk.ent")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    for name, text in tables(path).items():
        mine = os.path.join(HERE, "extract", name)
        if write:
            with open(mine, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(mine, encoding="utf-8", newline="") as f:
            if f.read() != text:
                faults.append(f"{name} is not what the entry gives")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    for f in faults:
        print("fault:", f)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
