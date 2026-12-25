#!/usr/bin/env python3
"""The six neighbours of the metal in seven crystals, computed from records of the Crystallography Open Database.

usage:
  python3 -I fetch.py DIR           download the files to DIR (or use those that are there), compute, compare with extract/
  python3 -I fetch.py --write DIR   the same, and write the file of extract/
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

Six crystals are the salts (NH4)2M(SO4)2·6H2O with M = Mn, Fe, Co, Ni, Cu, Zn; in each the metal has six water molecules. The
seventh is blue copper sulfate, CuSO4·5H2O, with two kinds of place for copper. The program reads the cell, the symmetry and
the places of metal and oxygen, and nothing else. It waits 4 seconds between two files.
"""

import csv
import io
import itertools
import math
import os
import re
import shlex
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
# record, metal, year of the paper, d electrons of the ion with two charges
RECORDS = [("2310445", "Mn", 1966, 5), ("2310448", "Fe", 1967, 6), ("2204139", "Co", 2004, 7), ("2009678", "Ni", 1994, 8),
           ("2019135", "Cu", 2013, 9), ("7231661", "Zn", 2018, 10), ("7061270", "Cu", 2022, 9)]
HEAD = ["record", "crystal", "metal", "d", "place", "atom", "times", "pm"]
# the file of 1994 gives the name of its symmetry, -P 2ybc, and not the list of its ways
P21C = ["x,y,z", "-x,y+1/2,-z+1/2", "-x,-y,-z", "x,-y+1/2,z+1/2"]
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def num(text):
    """'1.3208(16)' gives 1.3208: the value without its uncertainty."""
    return float(re.sub(r"\(\d+\)", "", text))


def read(text):
    """The cell, the ways of the symmetry, and the places of metal and oxygen."""
    cell = [num(re.search(rf"^_cell_{k}\s+(\S+)", text, re.M).group(1)) for k in
            ("length_a", "length_b", "length_c", "angle_alpha", "angle_beta", "angle_gamma")]
    lines, i, ways, atoms = [x.strip() for x in text.splitlines()], 0, [], []
    while i < len(lines):
        if lines[i] != "loop_":
            i += 1
            continue
        i, names, rows = i + 1, [], []
        while lines[i].startswith("_"):
            names.append(lines[i].split()[0])
            i += 1
        while i < len(lines) and lines[i] and not lines[i].startswith(("_", "loop_", "#", ";", "data_")):
            rows.append(lines[i])
            i += 1
        sym = [n for n in names if n in ("_symmetry_equiv_pos_as_xyz", "_space_group_symop_operation_xyz")]
        if sym:
            ways = [shlex.split(r)[names.index(sym[0])] if len(names) > 1 else r.strip("'\"") for r in rows]
        if "_atom_site_fract_x" in names:
            for r in rows:
                g = dict(zip(names, shlex.split(r)))
                sort = re.match(r"[A-Z][a-z]?", g.get("_atom_site_type_symbol") or g["_atom_site_label"]).group(0)
                if sort in ("O", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"):
                    atoms.append((g["_atom_site_label"], sort, [num(g[f"_atom_site_fract_{k}"]) for k in "xyz"]))
    if not ways and "'-P 2ybc'" in text:
        ways = P21C
    return cell, ways, atoms


def move(way, p):
    """The place p after one way of the symmetry, such as -x+1/2,y,-z."""
    out = []
    for e in way.replace(" ", "").lower().split(","):
        v = 0.0
        for sign, f, ax in re.findall(r"([+-]?)(?:(\d+/\d+|\d*\.?\d+)|([xyz]))", e):
            q = p["xyz".index(ax)] if ax else float(f.split("/")[0]) / float(f.split("/")[1]) if "/" in f else float(f)
            v += -q if sign == "-" else q
        out.append(v)
    return out


def length(cell, d):
    """The length in pm of a step d that is given in parts of the cell edges."""
    a, b, c = (100 * v for v in cell[:3])
    ca, cb, cg = (math.cos(math.radians(v)) for v in cell[3:])
    x, y, z = d[0] * a, d[1] * b, d[2] * c
    return math.sqrt(x * x + y * y + z * z + 2 * x * y * cg + 2 * x * z * cb + 2 * y * z * ca)


def compute(folder):
    out = []
    for record, metal, _year, d in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            cell, ways, atoms = read(f.read())
        crystal = "sulfate" if record == "7061270" else "double salt"
        for place, (label, _, o) in enumerate([a for a in atoms if a[1] == metal], 1):
            found = []
            for name, sort, p in atoms:
                if sort != "O":
                    continue
                spots = set()
                for way in ways:
                    q = move(way, p)
                    for shift in itertools.product((-2, -1, 0, 1, 2), repeat=3):
                        step = [q[k] - math.floor(q[k]) + shift[k] - o[k] for k in range(3)]
                        if length(cell, step) < 270:
                            spots.add(tuple(round(v, 5) + 0.0 for v in step))
                for r in sorted({round(length(cell, s), 1) for s in spots}):
                    found.append((r, name, sum(round(length(cell, s), 1) == r for s in spots)))
            for r, name, times in sorted(found):
                out.append([record, crystal, metal, d, place, name, times, f"{r:.1f}"])
    return out


def check():
    with open(os.path.join(HERE, "extract", "distances.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if {r["record"] for r in rows} != {r[0] for r in RECORDS}:
        fault("a record is missing")
    spread = {}
    for key, group in itertools.groupby(rows, key=lambda r: (r["record"], r["metal"], r["place"])):
        group = list(group)
        if sum(int(r["times"]) for r in group) != 6:
            fault(f"{key}: not six neighbours")
        pm = [float(r["pm"]) for r in group]
        spread[key] = max(pm) - min(pm)
        print(f"  {key[1]} {key[0]} place {key[2]}: {' '.join(r['times'] + ' at ' + r['pm'] for r in group)}   spread {spread[key]:.1f}   mean {sum(pm) / 3:.1f}")
    copper = [v for k, v in spread.items() if k[1] == "Cu"]
    other = [v for k, v in spread.items() if k[1] != "Cu"]
    if len(copper) != 3 or min(copper) < 3 * max(other):
        fault("the spread at copper is more than three times that of each other metal")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--check" not in sys.argv:
        if len(args) != 1:
            sys.exit(__doc__)
        os.makedirs(args[0], exist_ok=True)
        for record, *_ in RECORDS:
            path = os.path.join(args[0], record + ".cif")
            if not os.path.exists(path):
                ask = urllib.request.Request(f"https://www.crystallography.net/cod/{record}.cif", headers={"User-Agent": "generic-reader/1.0"})
                with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                    f.write(r.read())
                time.sleep(4)
        out = io.StringIO()
        w = csv.writer(out, lineterminator="\n")
        w.writerow(HEAD)
        w.writerows(compute(args[0]))
        path = os.path.join(HERE, "extract", "distances.csv")
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out.getvalue())
        elif open(path, encoding="utf-8").read() != out.getvalue():
            fault("extract/distances.csv is not what the records give")
    check()
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
