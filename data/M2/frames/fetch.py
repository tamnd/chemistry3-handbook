#!/usr/bin/env python3
"""Cells, distances and angles of eight crystals of M2, Chapter 13, computed from records of the Crystallography Open Database.

usage:
  python3 -I fetch.py DIR           download the records to DIR (or use those that are there), compute, compare with extract/
  python3 -I fetch.py --write DIR   the same, and write extract/cells.csv and extract/distances.csv
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

For each record the program puts all atoms into the cell with the symmetry operations of the record. Then it measures from one atom
to the nearest atoms of oxygen, also in the cells next to it, and the angle at the oxygen between two neighbouring small ions. It
waits 4 seconds between two files. The files extract/spinels.csv and extract/barium-titanate.csv were typed from the sources that
CITATION.md names.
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
# record, solid, formula, formula units, molar mass, temperature in K or nothing, [(label of an atom, name, number of oxygen neighbours)], label of B
RECORDS = [("1010031", "rhenium trioxide", "ReO3", 1, 234.20, "", [("Re1", "Re", 6)], "Re1"),
           ("9006864", "strontium titanate", "SrTiO3", 1, 183.48, "", [("Ti", "Ti", 6), ("SrA", "Sr", 12)], "Ti"),
           ("1567488", "calcium titanate", "CaTiO3", 4, 135.94, "298", [("Ti", "Ti", 6), ("Ca", "Ca", 12)], "Ti"),
           ("1513252", "barium titanate, first record", "BaTiO3", 1, 233.19, "300", [("Ti1", "Ti", 6), ("Ba1", "Ba", 12)], "Ti1"),
           ("2100858", "barium titanate, second record", "BaTiO3", 1, 233.19, "", [("Ti", "Ti", 6), ("Ba", "Ba", 12)], "Ti"),
           ("9002044", "spinel", "MgAl2O4", 8, 142.27, "299", [("Mg1", "small place", 4), ("Al2", "large place", 6)], None),
           ("9000926", "magnetite", "Fe3O4", 8, 231.53, "", [("FeA", "small place", 4), ("FeB", "large place", 6)], None),
           ("1543900", "magnesium chromite", "MgCr2O4", 8, 192.29, "293", [("Mg", "small place", 4), ("Cr", "large place", 6)], None)]
CELLS = ["record", "solid", "formula", "kelvin", "a_pm", "b_pm", "c_pm", "units", "density_g_cm3", "link_deg_small", "link_deg_large"]
DIST = ["record", "solid", "from", "neighbours", "distances_pm"]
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
                sites.append((w[head.index("_atom_site_label")], [exact(number(w[head.index("_atom_site_fract_" + k)])) for k in "xyz"]))
    if not ops and "'P 4 m m'" in text:                       # the record 2100858 names its symmetry and does not list the operations
        ops = [t.split(",") for t in ("x,y,z", "-x,-y,z", "-y,x,z", "y,-x,z", "-x,y,z", "x,-y,z", "y,x,z", "-y,-x,z")]
    for name, p in sites:
        for op in ops:
            q = [term(t, *p) % 1 for t in op]
            if not any(n == name and all(abs((a - b + 0.5) % 1 - 0.5) < 2e-3 for a, b in zip(q, o, strict=True)) for n, o in out):
                out.append((name, q))
    return out


def cell(text):
    a, b, c = (100 * field(text, "cell_length_" + k) for k in "abc")
    if any(abs(field(text, "cell_angle_" + k) - 90) > 1e-6 for k in ("alpha", "beta", "gamma")):
        fault("an angle of the cell is not 90 degrees")
    return a, b, c


def near(every, edge, p, want, count):
    """The `count` nearest atoms of oxygen (or of the label `want`) round the place p: a list of (distance, place in pm from p)."""
    out = []
    for name, q in every:
        if name == want or (want == "O" and name.startswith("O")):
            for step in itertools.product((-2, -1, 0, 1, 2), repeat=3):
                v = [(q[i] + step[i] - p[i]) * edge[i] for i in range(3)]
                d = math.sqrt(sum(t * t for t in v))
                if d > 1:
                    out.append((d, v))
    out.sort(key=lambda t: t[0])
    return out[:count]


def compute(folder):
    cells, dist = [], []
    for record, solid, formula, units, mass, kelvin, spots, small in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            text = f.read()
        edge, every = cell(text), atoms(text)
        density = units * mass / (6.02214076e23 * edge[0] * edge[1] * edge[2] * 1e-30)
        angles = []
        if small:                                           # the link B-O-B at each oxygen of the cell
            for name, q in every:
                if name.startswith("O"):
                    (d1, u), (d2, v) = near(every, edge, q, small, 2)
                    angles.append(math.degrees(math.acos(max(-1.0, sum(s * t for s, t in zip(u, v, strict=True)) / d1 / d2))))
        cells.append(dict(zip(CELLS, [record, solid, formula, kelvin, *(f"{x:.2f}" for x in edge), units, f"{density:.3f}",
                                      f"{min(angles):.1f}" if angles else "", f"{max(angles):.1f}" if angles else ""], strict=True)))
        for label, name, count in spots:
            p = next(q for n, q in every if n == label)
            d = [t for t, _ in near(every, edge, p, "O", count)]
            dist.append(dict(zip(DIST, [record, solid, name, count, " ".join(f"{t:.1f}" for t in d)], strict=True)))
    return cells, dist


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cells = {r["record"]: r for r in table("cells")}
    dist = {(r["record"], r["from"]): [float(t) for t in r["distances_pm"].split()] for r in table("distances")}
    place = {r["formula"]: float(r["u"]) for r in table("spinels")}
    if list(cells) != [r[0] for r in RECORDS]:
        fault("the records of extract/cells.csv are not those of the program")
    a = float(cells["9006864"]["a_pm"])
    if abs(dist["9006864", "Ti"][0] - a / 2) > 0.06 or abs(dist["9006864", "Sr"][0] - a / math.sqrt(2)) > 0.06:
        fault("the distances of strontium titanate are not a/2 and a/sqrt(2)")
    for record, u in (("9002044", 0.26171), ("9000926", 0.2547)):
        a = float(cells[record]["a_pm"])
        small, large = math.sqrt(3) * (u - 0.125) * a, a * math.sqrt((0.5 - u) ** 2 + 2 * (u - 0.25) ** 2)
        print(f"  {cells[record]['solid']:12s} u = {u}: {small:.1f} and {large:.1f} pm")
        if abs(small - dist[record, "small place"][0]) > 0.06 or abs(large - dist[record, "large place"][0]) > 0.06:
            fault(f"{record}: the two formulas with u do not give the distances of the record")
    for r in table("spinels"):
        if (r["order"] == "normal") != (place[r["formula"]] > 0.2555):
            print("  not where the paper expects it:", r["formula"])
    if len(place) != 10 or len(table("barium-titanate")) != 4:
        fault("a table that was typed is not complete")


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
        for name, head, rows in zip(("cells", "distances"), (CELLS, DIST), compute(args[0]), strict=True):
            out = io.StringIO()
            w = csv.DictWriter(out, head, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
            path = os.path.join(HERE, "extract", name + ".csv")
            if "--write" in sys.argv:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(out.getvalue())
            elif open(path, encoding="utf-8").read() != out.getvalue():
                fault(f"extract/{name}.csv is not what the records give")
    check()
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
