#!/usr/bin/env python3
"""Shortest distances in fifteen crystals of M2, Chapter 4, computed from records of the Crystallography Open Database, and radii of ions.

usage:
  python3 -I fetch.py DIR           download the records to DIR (or use those that are there), compute, compare with extract/
  python3 -I fetch.py --write DIR   the same, and write extract/distances.csv
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

For each record the program puts all atoms into the cell with the symmetry operations of the record, and looks for the nearest atoms
of the other element around the metal atom, also in the cells next to it. It gives the number of them, the shortest and the longest
distance and the mean. It waits 4 seconds between two files. The file extract/radii.csv was read from two copies of the table of
R. D. Shannon (see CITATION.md), which agree in all values.
"""

import csv
import io
import itertools
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
# record, solid, metal, its charge, the other element, neighbours of the metal, neighbours of the other atom
RECORDS = [("4121514", "lithium oxide", "Li", 1, "O", 4, 8), ("9008671", "magnesium oxide", "Mg", 2, "O", 6, 6),
           ("9008605", "calcium oxide", "Ca", 2, "O", 6, 6), ("9004141", "rutile", "Ti", 4, "O", 6, 3),
           ("9007457", "sodium fluoride", "Na", 1, "F", 6, 6), ("9008652", "potassium fluoride", "K", 1, "F", 6, 6),
           ("2300449", "fluorite", "Ca", 2, "F", 8, 4), ("9003308", "sodium chloride", "Na", 1, "Cl", 6, 6),
           ("9003112", "potassium chloride", "K", 1, "Cl", 6, 6), ("9008654", "potassium iodide", "K", 1, "I", 6, 6),
           ("9000107", "sphalerite", "Zn", 2, "S", 4, 4), ("9008862", "cadmium sulfide", "Cd", 2, "S", 4, 4),
           ("9008596", "silver bromide", "Ag", 1, "Br", 6, 6), ("1529745", "silver iodide", "Ag", 1, "I", 4, 4),
           ("9009138", "cadmium iodide", "Cd", 2, "I", 6, 3)]
CHARGE = {"O": -2, "S": -2, "F": -1, "Cl": -1, "Br": -1, "I": -1}
HEAD = ["record", "solid", "metal", "other", "charge", "neighbours", "back", "shortest_pm", "longest_pm", "mean_pm"]
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def number(text):
    return float(re.sub(r"\(\d+\)", "", text))


def field(text, name):
    return number(re.search(rf"^_{name}\s+(\S+)", text, re.M).group(1))


def loops(text):
    """All tables of the file as pairs (heads, rows)."""
    rows, k = text.splitlines(), 0
    while k < len(rows):
        if rows[k].strip() != "loop_":
            k += 1
            continue
        head, body, k = [], [], k + 1
        while rows[k].strip().startswith("_"):
            head.append(rows[k].strip())
            k += 1
        while k < len(rows) and rows[k].strip() and not rows[k].startswith(("_", "loop_", "#", "data_")):
            body.append(rows[k])
            k += 1
        yield head, body


def term(text, x, y, z):
    """The value of one part of an operation such as 1/2+x-y, without eval."""
    v = 0.0
    for sign, a, b, name in re.findall(r"([+-]?)(?:(\d+)/(\d+)|([xyz]))", text.replace(" ", "").lower()):
        w = {"x": x, "y": y, "z": z}[name] if name else int(a) / int(b)
        v += -w if sign == "-" else w
    return v


def exact(v):
    """A third is written as 0.33333 in many records."""
    return next((k / 3 for k in range(4) if abs(v - k / 3) < 4e-4), v)


def atoms(text):
    ops, sites, out = [], [], []
    for head, body in loops(text):
        if any(h in ("_space_group_symop_operation_xyz", "_symmetry_equiv_pos_as_xyz") for h in head):
            ops = [re.search(r"([^\s',]*[xyz][^,]*,[^,]*[xyz][^,]*,[^,]*[xyz][^,']*)", r, re.I).group(1).split(",") for r in body]
        if "_atom_site_fract_x" in head:
            for r in body:
                w = r.split()
                name = re.match(r"[A-Z][a-z]?", w[head.index("_atom_site_label")]).group(0)
                sites.append((name, [exact(number(w[head.index("_atom_site_fract_" + k)])) for k in "xyz"]))
    for name, p in sites:
        for op in ops:
            q = [term(t, *p) % 1 for t in op]
            if not any(n == name and all(abs((a - b + 0.5) % 1 - 0.5) < 2e-3 for a, b in zip(q, o, strict=True)) for n, o in out):
                out.append((name, q))
    return out


def around(text, metal, other, count):
    """The `count` shortest distances from one metal atom to atoms of the other element, and the next one."""
    a, b, c = (100 * field(text, "cell_length_" + k) for k in "abc")
    al, be, ga = (math.radians(field(text, "cell_angle_" + k)) for k in ("alpha", "beta", "gamma"))
    cx, cy = c * math.cos(be), c * (math.cos(al) - math.cos(be) * math.cos(ga)) / math.sin(ga)
    edge = [(a, 0, 0), (b * math.cos(ga), b * math.sin(ga), 0), (cx, cy, math.sqrt(c * c - cx * cx - cy * cy))]
    every = atoms(text)
    p = next(q for n, q in every if n == metal)
    d = []
    for n, q in every:
        if n == other:
            for step in itertools.product((-2, -1, 0, 1, 2), repeat=3):
                s = [q[i] + step[i] - p[i] for i in range(3)]
                d.append(math.sqrt(sum(sum(s[i] * edge[i][j] for i in range(3)) ** 2 for j in range(3))))
    d.sort()
    return d[:count], d[count]


def compute(folder):
    out = []
    for record, solid, metal, charge, other, near, back in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            d, following = around(f.read(), metal, other, near)
        if following < 1.15 * d[-1]:
            fault(f"{record}: the neighbours are not {near}, the next one is at {following:.1f} pm")
        out.append(dict(zip(HEAD, [record, solid, metal, other, charge, near, back, f"{d[0]:.1f}", f"{d[-1]:.1f}", f"{sum(d) / near:.1f}"], strict=True)))
    return out


def check():
    with open(os.path.join(HERE, "extract", "distances.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(os.path.join(HERE, "extract", "radii.csv"), encoding="utf-8") as f:
        size = {(r["ion"], int(r["charge"]), int(r["neighbours"])): float(r["radius_pm"]) for r in csv.DictReader(f)}
    if [r["record"] for r in rows] != [r[0] for r in RECORDS]:
        fault("the records of extract/distances.csv are not those of the program")
    far = []
    for r in rows:
        m = size[r["metal"], int(r["charge"]), int(r["neighbours"])]
        x = size.get((r["other"], CHARGE[r["other"]], int(r["back"])), size[r["other"], CHARGE[r["other"]], 6])
        miss = 100 * (float(r["mean_pm"]) / (m + x) - 1)
        print(f"  {r['solid']:20s} {r['mean_pm']:>6s}  {m:g} + {x:g} = {m + x:g}  {miss:+.1f} %")
        if miss < -4.5:
            far.append(r["metal"] + r["other"])
        elif r["other"] in "OF" and abs(miss) > 2.7:
            fault(f"{r['solid']}: an oxide or a fluoride is {miss:.1f} percent off")
    if far != ["AgBr", "AgI", "CdI"]:
        fault(f"the lab says that AgBr, AgI and CdI2 are far off, and here it is {far}")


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
        w = csv.DictWriter(out, HEAD, lineterminator="\n")
        w.writeheader()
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
