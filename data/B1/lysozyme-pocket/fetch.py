#!/usr/bin/env python3
"""The sugar in the pocket of lysozyme (Protein Data Bank, entry 1HEW): make the three tables of extract/ and check the numbers of the lab.

usage:
  python3 -I fetch.py DIR       download the entry to DIR, make the tables again and compare them with those of extract/
  python3 -I fetch.py --write DIR   the same, and write the tables
  python3 -I fetch.py --check   check the numbers of the lab only, without the network
"""

import csv
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/1HEW.pdb"
AROUND = (35, 52, 56, 57, 58, 59, 62, 63, 101, 103, 107, 108)      # the amino acids whose atoms are in atoms.csv
ALWAYS = {(35, "OE1"), (35, "OE2"), (52, "OD1"), (52, "OD2"), (101, "OD2"), (103, "OD1")}
HEAD = ("unit", "place", "atom", "element", "x", "y", "z")
# sugar atom of unit 1, then the nearest atom of the protein, then the distance in Å
LAB = {"N2": ("Ala", 107, "O", 2.80), "O3": ("Trp", 63, "NE1", 2.91), "O6": ("Trp", 62, "NE1", 2.91), "O7": ("Asn", 59, "N", 2.84),
       "C8": ("Trp", 108, "NE1", 3.28), "O1": ("Asp", 52, "OD1", 4.03)}
FAR = {(35, "OE2"): 5.95, (52, "OD1"): 4.03}                         # the nearest atom of all the sugar

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def gap(a, b):
    return math.dist([float(a[k]) for k in "xyz"], [float(b[k]) for k in "xyz"])


def tables(path):
    """The three tables as text, from the file of the entry."""
    rows = []
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] not in ("ATOM  ", "HETATM") or line[17:20] == "HOH" or line[16] not in " A":
                continue
            rows.append(dict(zip(HEAD, (line[17:20].strip().capitalize(), int(line[22:26]), line[12:16].strip(), line[76:78].strip(),
                                        line[30:38].strip(), line[38:46].strip(), line[46:54].strip()))))
    for r in rows:
        r["unit"] = "GlcNAc" if r["unit"] == "Nag" else r["unit"]
    sugar = [r for r in rows if r["unit"] == "GlcNAc"]
    protein = [r for r in rows if r["unit"] != "GlcNAc"]
    first = [r for r in sugar if r["place"] == 1]
    lab = first + [r for r in sugar if r["place"] in (2, 3) and r["atom"] == "O6"]
    near = sorted(protein, key=lambda r: min(gap(r, s) for s in first))
    must = [r for r in protein if (r["place"], r["atom"]) in ALWAYS]
    lab += sorted(must + [r for r in near if r not in must][:40 - len(lab) - len(must)], key=lambda r: r["place"])
    parts = {"lab.csv": lab, "atoms.csv": sugar + [r for r in protein if r["place"] in AROUND],
             "chain.csv": [r for r in protein if r["atom"] == "CA"]}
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
        return list(csv.DictReader(f))


def check():
    lab, atoms = read("lab.csv"), read("atoms.csv")
    if len(lab) != 40:
        fault(f"the lab has {len(lab)} atoms, and the text says 40")
    if len(read("chain.csv")) != 129:
        fault("the chain has not 129 amino acids")
    for table in (lab, atoms):
        protein = [r for r in table if r["unit"] != "GlcNAc"]
        for name, (unit, place, atom, far) in LAB.items():
            s = next(r for r in table if r["unit"] == "GlcNAc" and r["place"] == "1" and r["atom"] == name)
            p = min(protein, key=lambda r: gap(r, s))
            if table is lab:
                print(f"{name}: {p['unit']} {p['place']} {p['atom']}, {gap(p, s):.2f} Å")
            if (p["unit"], int(p["place"]), p["atom"]) != (unit, place, atom) or abs(gap(p, s) - far) > 0.006:
                fault(f"the lab says {unit} {place} {atom} at {far} Å for {name}")
    sugar = [r for r in atoms if r["unit"] == "GlcNAc"]
    for (place, atom), far in FAR.items():
        p = next(r for r in atoms if r["place"] == str(place) and r["atom"] == atom and r["unit"] != "GlcNAc")
        d = min(gap(p, s) for s in sugar)
        print(f"{p['unit']} {place} {atom} to the sugar: {d:.2f} Å")
        if abs(d - far) > 0.006:
            fault(f"the text says {far} Å")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "1HEW.pdb")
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
                fault(f"{name} is not what the entry gives")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
