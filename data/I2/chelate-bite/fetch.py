#!/usr/bin/env python3
"""How ligands hold a metal in fifteen crystals: distances, bites and bridges, computed from the Crystallography Open Database.

usage:
  python3 -I fetch.py DIR           download the files to DIR (or use those that are there), compute, compare with extract/
  python3 -I fetch.py --write DIR   the same, and write the files of extract/
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

The program reads the cell, the symmetry and the places of the atoms of each record, and nothing else. It does not copy the
distances that the authors give. Date of the first download: 2026-12-24. It waits 4 seconds between two files.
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
# record, year, the complex as the book writes it, the metal and its label in the file, the ligand that holds twice, atoms in its ring
BITES = [("1541970", 1963, "[Co(CO3)(NH3)4]+", "Co", "Co1", "carbonate", 4),
         ("7704756", 2020, "[Fe(C2O4)3]3-", "Fe", "Fe", "oxalate", 5),
         ("2200710", 2001, "[Co(en)3]3+", "Co", "Co1", "en", 5),
         ("7052006", 2008, "[Cr(en)3]3+", "Cr", "Cr1", "en", 5),
         ("2300357", 2011, "[Ni(en)3]2+", "Ni", "Ni1", "en", 5),
         ("2104880", 2011, "[Zn(en)3]2+", "Zn", "Zn1", "en", 5),
         ("7710003", 2022, "[Mn(en)3]2+", "Mn", "Mn1", "en", 5),
         ("2016055", 2007, "[Co(acac)3]", "Co", "Co1", "acac", 6),
         ("2201443", 2002, "[Ni(tn)3]2+", "Ni", "Ni", "tn", 6),
         ("2017857", 2010, "[Ni(SO4)2(cyclam)]2-", "Ni", "Ni1", "cyclam", 0)]     # 0: rings of two sizes, told apart by the angle
# record, year, what it is, the metal atoms, the atoms that hold two metals, the largest distance of a neighbour in pm
BRIDGES = [("1525674", 2000, "hexol ion", ("Co1", "Co2", "Co3", "Co4"), "O", 215),
           ("9009874", 1966, "CoCl2.2H2O", ("Co",), "Cl", 260)]
# record, year, what it is, the metal, its label, the largest distance of a neighbour in pm: which molecule gives which atom
HOLDS = [("4509867", 2014, "calcium etidronate", "Ca", "Ca1", 270),
         ("2203000", 2003, "silver with butane-1,4-diamine", "Ag", "Ag1", 240)]
FREE = ("2100664", 2006, "ethane-1,2-diamine alone", "N1")      # a crystal with no metal
METALS = {"Ag", "Ca", "Co", "Cr", "Fe", "K", "Mn", "Ni", "Zn"}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def num(text):
    """'1.3208(16)' gives 1.3208: the value without its uncertainty."""
    return float(re.sub(r"\(\d+\)", "", text))


def parts(line):
    try:
        return shlex.split(line)
    except ValueError:                      # a label such as O1' has a single quote
        return line.split()


def read(text):
    """The kelvin, the cell, the symmetry and the atoms (label, element, place) of a CIF."""
    def one(key):
        m = re.search(rf"^{key}\s+(\S+)", text, re.M)
        return m.group(1) if m else None

    cell = [num(one(f"_cell_length_{k}")) for k in "abc"] + [num(one(f"_cell_angle_{k}")) for k in ("alpha", "beta", "gamma")]
    kelvin = one("_diffrn_ambient_temperature") or one("_cell_measurement_temperature") or ""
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
            ways = [parts(r)[names.index(sym[0])] if len(names) > 1 else r.strip("'\"") for r in rows]
        if "_atom_site_fract_x" in names:
            for r in rows:
                g = dict(zip(names, parts(r)))
                at = [g[f"_atom_site_fract_{k}"] for k in "xyz"]
                if any(v in "?." for v in at):
                    continue
                sort = re.match(r"[A-Z][a-z]?", g.get("_atom_site_type_symbol") or g["_atom_site_label"]).group(0)
                atoms.append((g["_atom_site_label"], sort, [num(v) for v in at]))
    return kelvin.split("(")[0], cell, ways, atoms


def axes(cell):
    """The three edges of the cell in pm as columns of a matrix."""
    a, b, c = (100 * v for v in cell[:3])
    al, be, ga = (math.radians(v) for v in cell[3:])
    ca, cb, cg, sg = math.cos(al), math.cos(be), math.cos(ga), math.sin(ga)
    v = math.sqrt(1 - ca**2 - cb**2 - cg**2 + 2 * ca * cb * cg)
    return [[a, b * cg, c * cb], [0, b * sg, c * (ca - cb * cg) / sg], [0, 0, c * v / sg]]


def move(way, p):
    out = []
    for e in way.replace(" ", "").lower().split(","):
        v = 0.0
        for sign, f, ax in re.findall(r"([+-]?)(\d+/\d+|\d*\.?\d+)?([xyz])?", e):
            if not f and not ax:
                continue
            q = 1.0
            if f:
                q = float(f.split("/")[0]) / float(f.split("/")[1]) if "/" in f else float(f)
            if ax:
                q *= p["xyz".index(ax)]
            v += -q if sign == "-" else q
        out.append(v)
    return out


def around(cell, ways, atoms, label, reach):
    """The place of the metal in pm and all atoms but hydrogen within reach of it."""
    m = axes(cell)

    def cart(p):
        return tuple(sum(m[i][j] * p[j] for j in range(3)) for i in range(3))

    o = cart(next(a[2] for a in atoms if a[0] == label))
    out = []
    for name, sort, p in atoms:
        if sort in ("H", "D"):
            continue
        for way in ways:
            q = [x % 1 for x in move(way, p)]
            for shift in itertools.product((-2, -1, 0, 1, 2), repeat=3):
                r = cart([q[k] + shift[k] for k in range(3)])
                if math.dist(r, o) < reach and all(math.dist(r, x[2]) > 10 for x in out):
                    out.append((name, sort, r))
    return o, out


def molecules(points):
    """A number for each atom that is not a metal: atoms of one molecule have the same one."""
    light = [k for k, p in enumerate(points) if p[1] not in METALS]
    up = {k: k for k in light}

    def top(k):
        while up[k] != k:
            k = up[k]
        return k

    for i, j in itertools.combinations(light, 2):
        if math.dist(points[i][2], points[j][2]) < (195 if "P" in (points[i][1], points[j][1]) else 170):
            up[top(i)] = top(j)
    return {k: top(k) for k in light}


def near_zero(v):
    """One digit, and never -0.0."""
    return f"{round(v, 1) + 0.0:.1f}"


def angle(o, p, q):
    a, b = [x - y for x, y in zip(p, o)], [x - y for x, y in zip(q, o)]
    return math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(a, b)) / math.hypot(*a) / math.hypot(*b)))))


def compute(folder):
    bites, places, bridges, holds = [], [], [], []
    for record, year, name, metal, label, ligand, ring in BITES:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            kelvin, cell, ways, atoms = read(f.read())
        o, points = around(cell, ways, atoms, label, 700)
        which = molecules(points)
        donors = sorted((k for k in which if points[k][1] in "NO" and math.dist(points[k][2], o) < 235), key=lambda k: math.dist(points[k][2], o))
        if len(donors) != 6:
            fault(f"{record}: {len(donors)} donor atoms")
        for i, j in itertools.combinations(donors, 2):
            p, q = points[i][2], points[j][2]
            if which[i] == which[j] and angle(o, p, q) < 150:
                atoms_in_ring = ring or (5 if angle(o, p, q) < 90 else 6)
                bites.append([record, year, kelvin, name, metal, ligand, atoms_in_ring, points[i][0], points[j][0], f"{math.dist(p, o):.1f}",
                              f"{math.dist(q, o):.1f}", f"{angle(o, p, q):.2f}", f"{math.dist(p, q):.1f}"])
        if record in ("2300357", "1541970", "2016055"):
            held = {which[k] for k in donors}
            for k in [k for k in which if which[k] in held]:
                places.append([record, points[k][1], points[k][0], which[k], *(near_zero(v - w) for v, w in zip(points[k][2], o))])
    for record, _, name, metals, donor, cut in BRIDGES:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            kelvin, cell, ways, atoms = read(f.read())
        o, points = around(cell, ways, atoms, metals[0], 900)
        hearts = [k for k, p in enumerate(points) if p[0] in metals]
        if name == "hexol ion":                     # only the three outer cobalt atoms of this ion
            hearts = [k for k in hearts if math.dist(points[k][2], o) < 400]
        for k, (label, sort, p) in enumerate(points):
            if sort != donor:
                continue
            near = sorted((h for h in hearts if math.dist(points[h][2], p) < cut), key=lambda h: (math.dist(points[h][2], o), math.dist(points[h][2], p)))
            if len(near) == 2 and math.dist(points[near[0]][2], o) < 1:
                a, b = (points[h][2] for h in near)
                bridges.append([record, name, label, points[near[0]][0], points[near[1]][0], f"{math.dist(p, a):.1f}", f"{math.dist(p, b):.1f}",
                                f"{angle(p, a, b):.1f}", f"{math.dist(a, b):.1f}"])
        for h in hearts:
            if math.dist(points[h][2], o) > (400 if name == "hexol ion" else 1):
                continue
            for p in points:
                if p[1] in ("N", "O", "Cl") and math.dist(p[2], points[h][2]) < cut:
                    places.append([record, p[1], p[0], points[h][0], *(near_zero(v - w) for v, w in zip(p[2], o))])
            places.append([record, "Co", points[h][0], points[h][0], *(near_zero(v - w) for v, w in zip(points[h][2], o))])
    for record, _, name, metal, label, cut in HOLDS:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            kelvin, cell, ways, atoms = read(f.read())
        o, points = around(cell, ways, atoms, label, 900)
        which = molecules(points)
        near = sorted((k for k in which if points[k][1] in "NO" and math.dist(points[k][2], o) < cut), key=lambda k: math.dist(points[k][2], o))
        order = list(dict.fromkeys(which[k] for k in near))
        for k in near:
            size = sum(which[j] == which[k] for j in which)
            holds.append([record, name, metal, points[k][0], points[k][1], "ABCDEFG"[order.index(which[k])], size, f"{math.dist(points[k][2], o):.1f}"])
    record, _, name, label = FREE
    with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
        kelvin, cell, ways, atoms = read(f.read())
    o, points = around(cell, ways, atoms, label, 700)
    which = molecules(points)
    me = next(k for k in which if math.dist(points[k][2], o) < 1)
    for k in which:
        if which[k] == which[me] and points[k][1] == "N" and k != me:
            holds.append([record, name, "none", points[k][0], "N", "A", sum(which[j] == which[me] for j in which), f"{math.dist(points[k][2], o):.1f}"])
    bites.sort(key=lambda r: ([b[0] for b in BITES].index(r[0]), r[7]))
    bridges.sort()
    places.sort()
    return {"bites.csv": (["record", "year", "kelvin", "complex", "metal", "ligand", "ring", "atom_1", "atom_2", "metal_1_pm", "metal_2_pm",
                           "angle_deg", "apart_pm"], bites),
            "bridges.csv": (["record", "what", "atom", "metal_1", "metal_2", "to_metal_1_pm", "to_metal_2_pm", "angle_deg", "metals_apart_pm"], bridges),
            "holds.csv": (["record", "what", "metal", "atom", "element", "molecule", "heavy_atoms_in_it", "pm"], holds),
            "places.csv": (["record", "element", "atom", "part", "x_pm", "y_pm", "z_pm"], places)}


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The triangle of metal and two donor atoms closes, and the statements of the chapter hold."""
    bites = table("bites.csv")
    for r in bites:
        a, b, t, d = (float(r[k]) for k in ("metal_1_pm", "metal_2_pm", "angle_deg", "apart_pm"))
        if abs(math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(t))) - d) > 0.15:
            fault(f"the triangle does not close: {r}")
    en = {}
    for r in bites:
        if r["ligand"] == "en":
            en.setdefault(r["metal"], []).append([(float(r["metal_1_pm"]) + float(r["metal_2_pm"])) / 2, float(r["angle_deg"]), float(r["apart_pm"])])
    mean = {m: [sum(v) / len(v) for v in zip(*rows)] for m, rows in en.items()}
    order = sorted(mean, key=lambda m: mean[m][0])
    if order != ["Co", "Cr", "Ni", "Zn", "Mn"] or any(len(v) != 3 for v in en.values()):
        fault(f"the five complexes with en: {order}")
    for (_, a, d), (_, b, e) in itertools.pairwise([mean[m] for m in order]):
        if not (b < a and e > d):
            fault("a longer bond has a smaller angle and a slightly larger distance of the donor atoms")
    for m in order:
        print(f"  {m}: metal to N {mean[m][0]:.1f} pm, angle {mean[m][1]:.1f}, N to N {mean[m][2]:.1f} pm")
    hexol = [r for r in table("bridges.csv") if r["what"] == "hexol ion"]
    if len(hexol) != 6 or len({r["metal_2"] for r in hexol}) != 3:
        fault("the hexol ion has six bridges to three outer cobalt atoms")
    holds = table("holds.csv")
    calcium = [r["molecule"] for r in holds if r["metal"] == "Ca"]
    if len(calcium) != 7 or sorted(calcium.count(m) for m in set(calcium)) != [1, 1, 2, 3]:
        fault("calcium has seven neighbours from three etidronate ions and one water")
    silver = [r["molecule"] for r in holds if r["metal"] == "Ag"]
    if len(silver) != 2 or len(set(silver)) != 2:
        fault("silver has one N of each of two molecules")
    free = [float(r["pm"]) for r in holds if r["metal"] == "none"]
    if len(free) != 1 or free[0] < 1.3 * max(v[2] for v in mean.values()):
        fault("the free molecule is stretched")
    cyclam = [(r["ring"], float(r["angle_deg"])) for r in bites if r["ligand"] == "cyclam"]
    if len(cyclam) != 4 or abs(sum(a for _, a in cyclam) - 360) > 0.1:
        fault("four bites of cyclam go once round the metal")
    chain = [r for r in table("bridges.csv") if r["what"] == "CoCl2.2H2O"]
    if len(chain) != 4:
        fault("the chain has four bridges on each cobalt")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--check" not in sys.argv:
        if len(args) != 1:
            sys.exit(__doc__)
        os.makedirs(args[0], exist_ok=True)
        for record in [r[0] for r in BITES + BRIDGES + HOLDS] + [FREE[0]]:
            path = os.path.join(args[0], record + ".cif")
            if not os.path.exists(path):
                ask = urllib.request.Request(f"https://www.crystallography.net/cod/{record}.cif", headers={"User-Agent": "generic-reader/1.0"})
                with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                    f.write(r.read())
                time.sleep(4)
        for name, (head, rows) in compute(args[0]).items():
            out = io.StringIO()
            w = csv.writer(out, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
            path = os.path.join(HERE, "extract", name)
            if "--write" in sys.argv:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(out.getvalue())
            elif open(path, encoding="utf-8").read() != out.getvalue():
                fault(f"extract/{name} is not what the records give")
    check()
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
