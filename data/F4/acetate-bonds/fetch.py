#!/usr/bin/env python3
"""Two bonds from carbon to oxygen in acetic acid and in three acetates: read them from the Crystallography Open Database.

usage:
  python3 -I fetch.py DIR           download the four files to DIR, read them, and compare with the files of extract/
  python3 -I fetch.py --write DIR   the same, and write the files of extract/
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-23. The program waits 4 seconds between two files.

The checks do the work of the lab: the length of each bond is computed from the places of the atoms and compared with the
length that the authors give.
"""

import csv
import io
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
# entry of the COD, name, carbon of the bonds, its two oxygen atoms, the carbon of the methyl group; and one hydrogen atom
CRYSTALS = [("2008187", "acetic acid", "C1", ("O1", "O2"), "C2", None),
            ("7229207", "ethylammonium acetate", "C3", ("O1", "O2"), "C4", None),
            ("7229205", "hydroxylammonium acetate", "C2", ("O1", "O2"), "C1", "H3"),
            ("4500141", "lithium acetate dihydrate", "C1", ("O1", "O1"), "C2", None)]
EDGES = ("a", "b", "c", "alpha", "beta", "gamma")
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def plain(text):
    """'1.3208(16)' gives '1.3208': the value without its uncertainty."""
    return re.sub(r"\(\d+\)", "", text)


def loops(text):
    """The tables of a CIF as (names, rows). Enough for the tables of atoms and bonds, which have one row in each line."""
    lines, i, out = text.splitlines(), 0, []
    while i < len(lines):
        if lines[i].strip() != "loop_":
            i += 1
            continue
        i, names, rows = i + 1, [], []
        while i < len(lines) and lines[i].startswith("_"):
            names.append(lines[i].strip())
            i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("_", "loop_", "#", ";")):
            rows.append(lines[i].split())
            i += 1
        out.append((names, rows))
    return out


def read(folder):
    cells, atoms, bonds = [], [], []
    for entry, name, carbon, oxygen, methyl, hydrogen in CRYSTALS:
        with open(os.path.join(folder, entry + ".cif"), encoding="latin-1") as f:
            text = f.read()

        def one(key, text=text):
            return re.search(rf"^{key}\s+(\S+)", text, re.M).group(1)

        cells.append([entry, name, plain(one("_diffrn_ambient_temperature")), *(plain(one(f"_cell_length_{k}")) for k in "abc"),
                      *(plain(one(f"_cell_angle_{k}")) for k in ("alpha", "beta", "gamma"))])
        for names, rows in loops(text):
            if "_atom_site_fract_x" in names:
                at = {r[names.index("_atom_site_label")]: [r[names.index(f"_atom_site_fract_{k}")] for k in "xyz"] for r in rows}
                atoms += [[entry, a, *map(plain, at[a])] for a in dict.fromkeys((carbon, *oxygen, methyl, hydrogen)) if a]
            if "_geom_bond_distance" in names:
                for r in rows:
                    p, q, d = r[0], r[1], r[names.index("_geom_bond_distance")]
                    if carbon in (p, q) and (p in oxygen or q in oxygen):
                        value, last = re.fullmatch(r"([\d.]+)\((\d+)\)", d).groups()
                        off = int(last) / 10 ** len(value.split(".")[1])
                        bonds.append([entry, p if p in oxygen else q, f"{100 * float(value):.2f}", f"{100 * off:.2f}"])
    out = {}
    for file, head, rows in (("cells.csv", ("cod_entry", "crystal", "temperature_k", *EDGES), cells),
                             ("atoms.csv", ("cod_entry", "atom", "x", "y", "z"), atoms),
                             ("bonds.csv", ("cod_entry", "oxygen", "length_pm", "uncertainty_pm"), bonds)):
        s = io.StringIO()
        w = csv.writer(s, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
        out[file] = s.getvalue()
    return out


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cells = {r["cod_entry"]: r for r in table("cells.csv")}
    at = {(r["cod_entry"], r["atom"]): [float(r[k]) for k in "xyz"] for r in table("atoms.csv")}
    bonds = table("bonds.csv")

    def length(entry, p, q, shift=(0, 0, 0)):
        a, b, c, al, be, ga = (float(cells[entry][k]) for k in EDGES)
        x, y, z = (e * (v - u + s) for e, u, v, s in zip((a, b, c), p, q, shift, strict=True))
        al, be, ga = (math.cos(math.radians(t)) for t in (al, be, ga))
        return 100 * math.sqrt(x * x + y * y + z * z + 2 * y * z * al + 2 * x * z * be + 2 * x * y * ga)

    for entry, name, carbon, oxygen, _, hydrogen in CRYSTALS:
        rows = [r for r in bonds if r["cod_entry"] == entry]
        if len(rows) != 2 or [r["oxygen"] for r in rows] != list(oxygen):
            fault(f"{name}: not one row for each of the two bonds")
            continue
        for r in rows:
            got = length(entry, at[entry, carbon], at[entry, r["oxygen"]])
            if abs(got - float(r["length_pm"])) > 0.05:
                fault(f"{name}, {r['oxygen']}: the places of the atoms give {got:.2f} pm, and the authors have {r['length_pm']} pm")
        d = abs(float(rows[0]["length_pm"]) - float(rows[1]["length_pm"]))
        off = math.hypot(*(float(r["uncertainty_pm"]) for r in rows))
        print(f"{name}: {rows[0]['length_pm']} and {rows[1]['length_pm']} pm, a difference of {d:.2f} pm, uncertain by {off:.2f} pm")
        if hydrogen:
            near = {o: length(entry, at[entry, hydrogen], at[entry, o]) for o in oxygen}
            print(f"  the hydrogen atom of the O-H group is {near['O2']:.0f} pm from O2 and {near['O1']:.0f} pm from O1")
            if round(near["O2"]) != 156:
                fault("the hydrogen atom is not 156 pm from O2")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        for i, row in enumerate(CRYSTALS):
            path = os.path.join(args[0], row[0] + ".cif")
            if os.path.exists(path):
                continue
            time.sleep(4 if i else 0)
            url = f"https://www.crystallography.net/cod/{row[0]}.cif"
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        for name, text in read(args[0]).items():
            path = os.path.join(HERE, "extract", name)
            if write:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            else:
                with open(path, encoding="utf-8") as f:
                    if f.read() != text:
                        fault(f"{name} is not what the files of the database give today")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
