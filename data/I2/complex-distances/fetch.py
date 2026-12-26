#!/usr/bin/env python3
"""Distances, angles and hands of three cobalt(III) ions that have isomers, computed from the Crystallography Open Database.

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
# record, year, state of the crystal, kelvin of the paper when the file has none, the metal in the file
NITRO = [("2006152", 1997, "no lamp", "", "Co1"),
         ("2100829", 1992, "before the lamp", "116", "Co"),
         ("2100830", 1992, "after 40 minutes", "116", "Co"),
         ("2100831", 1992, "after 150 minutes", "116", "Co")]
SECOND = {"2100830": ("O(2)", "N(5)", "O(3)"), "2100831": ("O(2)", "N(5)", "O(3)")}     # the atoms of the nitrito part
PROPELLER = ("2200710", 2001, "Co1")
HEXOL = ("1525674", 2000, ("Co1", "Co2", "Co3", "Co4"))
METALS = {"Co", "I", "Cl"}
# the files of 1992 give the name of the symmetry, C 1 2/c 1, and not the list of its ways
C2C = [f"{x}{a},{y}{a},{z}" for a in ("", "+1/2") for x, y, z in (("x", "y", "z"), ("-x", "y", "-z+1/2"), ("-x", "-y", "-z"), ("x", "-y", "z+1/2"))]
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
                if math.dist(r, o) < reach and all(x[0] != name or math.dist(r, x[2]) > 10 for x in out):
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




def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def hand(pairs):
    """The hand of three pairs of donor atoms round a metal in the origin, and the mean turn from the lower to the upper end in degrees.

    Of the eight faces of the octahedron two have no pair on an edge. The threefold axis goes through the middles of these two.
    Take one end of each pair for the upper face. Going up along a pair, the turn round the axis is clockwise when somebody looks
    along the axis away from himself: a right screw, Δ. The other way round: a left screw, Λ.
    """
    best = None
    for pick in itertools.product((0, 1), repeat=3):
        up = [p[k] for p, k in zip(pairs, pick)]
        low = [p[1 - k] for p, k in zip(pairs, pick)]
        if any(dot(x, y) < -0.5 * math.hypot(*x) * math.hypot(*y) for x, y in itertools.chain(itertools.combinations(up, 2), itertools.combinations(low, 2))):
            continue                                                    # two atoms across from each other are not one face
        axis = [sum(p[i] for p in up) - sum(p[i] for p in low) for i in range(3)]
        size = math.hypot(*axis)
        axis = [v / size for v in axis]
        turns = []
        for x, y in zip(low, up):
            x, y = ([v - dot(q, axis) * w for v, w in zip(q, axis)] for q in (x, y))
            turns.append(math.degrees(math.atan2(dot(axis, cross(x, y)), dot(x, y))))
        best = sum(turns) / 3
    return ("Δ" if best > 0 else "Λ"), best


def load(folder, record):
    with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
        text = f.read()
    kelvin, cell, ways, atoms = read(text)
    if not ways and "'-C 2yc'" in text:
        ways = C2C
    return kelvin, cell, ways, atoms


def compute(folder):
    distances, angles, places, hands = [], [], [], []
    for record, year, state, kelvin, label in NITRO:
        k, cell, ways, atoms = load(folder, record)
        o, points = around(cell, ways, atoms, label, 420)
        kelvin = k or kelvin
        second = SECOND.get(record, ())
        near = [p for p in points if p[1] in "NO" and math.dist(p[2], o) < 215]
        nitro = next(p for p in near if any(q[1] == "O" and q[0] not in second and math.dist(p[2], q[2]) < 140 for q in points))
        for p in sorted(near, key=lambda p: math.dist(p[2], o)):
            if p[0] in second:
                continue
            distances.append([record, year, state, kelvin, "N of NO2" if p is nitro else "N of NH3", p[0], f"{math.dist(p[2], o):.1f}"])
            places.append([record, p[1], p[0], "nitro" if p is nitro else "ammonia", *(near_zero(v - w) for v, w in zip(p[2], o))])
        oxygen = [q for q in points if q[1] == "O" and q[0] not in second and math.dist(q[2], nitro[2]) < 140]
        for q in oxygen:
            distances.append([record, year, state, kelvin, "N to O in NO2", q[0], f"{math.dist(q[2], nitro[2]):.1f}"])
            places.append([record, "O", q[0], "nitro", *(near_zero(v - w) for v, w in zip(q[2], o))])
        angles.append([record, state, "O-N-O in NO2", f"{angle(nitro[2], oxygen[0][2], oxygen[1][2]):.1f}"])
        angles.append([record, state, "Co-N-O", f"{angle(nitro[2], o, oxygen[0][2]):.1f}"])
        if second:
            first, middle, last = second
            a = next(p for p in points if p[0] == first and math.dist(p[2], o) < 215)
            b = min((p for p in points if p[0] == middle), key=lambda p: (round(math.dist(p[2], a[2])), p[2]))
            c = min((p for p in points if p[0] == last), key=lambda p: math.dist(p[2], b[2]))
            for name, p in ((first, a), (middle, b), (last, c)):
                places.append([record, name[0], name, "nitrito", *(near_zero(v - w) for v, w in zip(p[2], o))])
            angles.append([record, state, "Co-O-N", f"{angle(a[2], o, b[2]):.1f}"])
            angles.append([record, state, "O-N-O in ONO", f"{angle(b[2], a[2], c[2]):.1f}"])
        places.append([record, "Co", label, "metal", "0.0", "0.0", "0.0"])
    record, year, label = PROPELLER
    kelvin, cell, ways, atoms = load(folder, record)
    o, points = around(cell, ways, atoms, label, 700)
    which = molecules(points)
    donors = [k for k in which if points[k][1] == "N" and math.dist(points[k][2], o) < 215]
    held = sorted({which[k] for k in donors})
    for k in sorted(donors, key=lambda k: math.dist(points[k][2], o)):
        distances.append([record, year, "no lamp", kelvin, "N of en", points[k][0], f"{math.dist(points[k][2], o):.1f}"])
    pairs = [[[v - w for v, w in zip(points[k][2], o)] for k in donors if which[k] == h] for h in held]
    sign, turn = hand(pairs)
    hands.append([record, "[Co(en)3]3+", label, sign, f"{turn:.1f}"])
    for k in which:
        if which[k] in held:
            places.append([record, points[k][1], points[k][0], f"en {held.index(which[k]) + 1}", *(near_zero(v - w) for v, w in zip(points[k][2], o))])
    places.append([record, "Co", label, "metal", "0.0", "0.0", "0.0"])
    record, year, metals = HEXOL
    kelvin, cell, ways, atoms = load(folder, record)
    o, points = around(cell, ways, atoms, metals[0], 900)
    hearts = [p for p in points if p[0] in metals and math.dist(p[2], o) < 400]
    outer = [p for p in hearts if math.dist(p[2], o) > 1]
    pairs = []
    for m in outer:
        two = [p for p in points if p[1] == "O" and math.dist(p[2], m[2]) < 215 and math.dist(p[2], o) < 215]
        pairs.append([[v - w for v, w in zip(p[2], o)] for p in two])
    sign, turn = hand(pairs)
    hands.append([record, "[Co4(OH)6(NH3)12]6+", metals[0], sign, f"{turn:.1f}"])
    for m in hearts:
        places.append([record, "Co", m[0], "metal", *(near_zero(v - w) for v, w in zip(m[2], o))])
        for p in points:
            if p[1] in "NO" and math.dist(p[2], m[2]) < 215:
                between = p[1] == "O" and math.dist(p[2], o) < 215
                if m[0] == metals[0] or not between:
                    places.append([record, p[1], p[0], "bridge" if between else f"ammonia on {m[0]}", *(near_zero(v - w) for v, w in zip(p[2], o))])
                if p[1] == "N":
                    distances.append([record, year, "no lamp", kelvin or "open", "N of NH3", f"{p[0]} on {m[0]}", f"{math.dist(p[2], m[2]):.1f}"])
    distances.sort(key=lambda r: (r[0], r[4], r[6], r[5]))
    places.sort()
    return {"distances.csv": (["record", "year", "state", "kelvin", "what", "atom", "pm"], distances),
            "angles.csv": (["record", "state", "what", "degrees"], angles),
            "hands.csv": (["record", "complex", "metal", "hand", "turn_deg"], hands),
            "places.csv": (["record", "element", "atom", "part", "x_pm", "y_pm", "z_pm"], places)}


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The statements of the chapter hold in the numbers."""
    rows = table("distances.csv")
    for record, *_ in NITRO:
        nitro = [float(r["pm"]) for r in rows if r["record"] == record and r["what"] == "N of NO2"]
        ammonia = [float(r["pm"]) for r in rows if r["record"] == record and r["what"] == "N of NH3"]
        if len(nitro) != 1 or len(ammonia) != 5 or not nitro[0] < min(ammonia):
            fault(f"{record}: the nitrogen of NO2 is the nearest of six")
        else:
            print(f"  {record}: NO2 {nitro[0]:.1f} pm, NH3 {min(ammonia):.1f} to {max(ammonia):.1f} pm")
    en = [float(r["pm"]) for r in rows if r["what"] == "N of en"]
    if len(en) != 6 or max(en) - min(en) > 3.5:
        fault("six nitrogen atoms of en at nearly one distance")
    hands = {r["complex"]: r for r in table("hands.csv")}
    if hands["[Co(en)3]3+"]["hand"] != "Λ":
        fault("the title of the paper says Λ, and the places of the atoms must give the same hand")
    where = table("places.csv")
    hexol = [r for r in where if r["record"] == HEXOL[0]]
    count = {e: sum(r["element"] == e for r in hexol) for e in ("Co", "O", "N", "C")}
    if count != {"Co": 4, "O": 6, "N": 12, "C": 0}:
        fault(f"the hexol ion: {count}")
    for r in table("hands.csv"):                        # the hand again from the written places, with a mixed product
        if r["record"] == PROPELLER[0]:
            parts_ = {}
            for q in where:
                if q["record"] == r["record"] and q["element"] == "N":
                    parts_.setdefault(q["part"], []).append([float(q[k]) for k in ("x_pm", "y_pm", "z_pm")])
            sticks = [([a - b for a, b in zip(p, q)], [a + b for a, b in zip(p, q)]) for p, q in parts_.values()]
            m = [s[1] for s in sticks]                  # from the metal to the middle of each stick
            axis = cross([a - b for a, b in zip(m[1], m[0])], [a - b for a, b in zip(m[2], m[0])])
            side = 0
            for stick, mid in sticks:                   # a stick that goes up along the axis: to which side does it lean?
                s = stick if dot(stick, axis) > 0 else [-v for v in stick]
                side += dot(axis, cross(mid, s)) > 0
            if side not in (0, 3) or ("Δ" if side == 3 else "Λ") != r["hand"]:
                fault("the second way gives another hand")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--check" not in sys.argv:
        if len(args) != 1:
            sys.exit(__doc__)
        os.makedirs(args[0], exist_ok=True)
        for record in [r[0] for r in NITRO] + [PROPELLER[0], HEXOL[0]]:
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
