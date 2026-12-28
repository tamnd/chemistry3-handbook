"""Fetch the crystals of the data set phosphine-map and compute distances, angles and cones round the metal.

Records of the Crystallography Open Database: complexes with phosphines and with N-heterocyclic carbenes, and one free phosphine. The
script grows one molecule from the atoms of the file with the moves of the crystal, and measures it.

usage:
  python3 -I fetch.py DIR           download the records to DIR, compute, compare with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write crystals.csv, cones.csv and atoms.csv in extract/
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-28. The files phosphines.csv, carbenes.csv, buried.csv, holds.csv and pressed.csv were typed from the
sources that they name, and no program writes them.
"""

import csv
import hashlib
import itertools
import math
import os
import re
import shlex
import sys
import time
import urllib.request

URL = "https://www.crystallography.net/cod/{}.cif"
HERE = os.path.dirname(os.path.abspath(__file__))
# record, the atom where the molecule begins
RECORDS = {
    "2010658": "P1",
    "2227473": "C1",
    "2000979": "Pd",
    "4102955": "Ir1",
    "4114645": "Ru1",
    "4100003": "Ni1",
    "2220887": "Pd1A",
    "2003369": "Pd",
    "2009005": "Pd1",
    "4102096": "Cu1",
    "4110954": "Pd1",
}
RADIUS = {
    "H": 0.31,
    "C": 0.76,
    "N": 0.71,
    "O": 0.66,
    "P": 1.07,
    "Cl": 1.02,
    "S": 1.05,
    "F": 0.57,
    "B": 0.84,
    "Br": 1.2,
    "I": 1.39,
    "Ru": 1.46,
    "Ir": 1.41,
    "Pd": 1.39,
    "Ni": 1.24,
    "Cu": 1.32,
}
# this file names its space group, P 1 21/a 1, and does not list the moves; the metal stands on a centre
MOVES = {"2000979": ["x,y,z", "-x,-y,-z"]}
METALS = ("Ru", "Ir", "Pd", "Ni", "Cu")
FAR, HYDROGEN = 2.28, 1.00  # Tolman's distance and the radius of hydrogen, in angstroms

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def plain(word):
    return 1.0 if word in ".?" else float(re.sub(r"\(\d+\)", "", word))


def loops(text):
    """The tables of the file as (keys, rows)."""
    lines, k, out = text.split("\n"), 0, []
    while k < len(lines):
        if lines[k].strip() != "loop_":
            k += 1
            continue
        k += 1
        keys, rows, row = [], [], []
        while lines[k].strip().startswith("_"):
            keys.append(lines[k].split()[0])
            k += 1
        while (
            k < len(lines)
            and lines[k].strip()
            and not lines[k].startswith(("loop_", "_", "#", ";"))
        ):
            try:
                row += shlex.split(lines[k])
            except ValueError:
                row += lines[k].split()
            while len(row) >= len(keys):
                rows.append(row[: len(keys)])
                row = row[len(keys) :]
            k += 1
        out.append((keys, rows))
    return out


def moved(move, place):
    """A move of the crystal, as -x+1/2,y,-z, at a place."""
    out = []
    for term in move.replace(" ", "").lower().split(","):
        total = 0.0
        for sign, part in re.findall(r"([+-]?)([xyz]|\d+/\d+|\d*\.?\d+)", term):
            if part in "xyz":
                v = place["xyz".index(part)]
            else:
                top, _, low = part.partition("/")
                v = float(top) / float(low or 1)
            total += -v if sign == "-" else v
        out.append(total)
    return out


def grow(path, first, moves=("x,y,z",)):
    """The molecule round the atom first: the temperature, the atoms as (label, kind, place in angstroms from first), and the bonds."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    find = lambda key: plain(re.search(re.escape(key) + r"\s+(\S+)", text).group(1))
    a, b, c = (find("_cell_length_" + k) for k in "abc")
    al, be, ga = (
        math.radians(find("_cell_angle_" + k)) for k in ("alpha", "beta", "gamma")
    )
    cy = (math.cos(al) - math.cos(be) * math.cos(ga)) / math.sin(ga)
    cz = math.sqrt(1 - math.cos(be) ** 2 - cy**2)
    straight = lambda p: (
        a * p[0] + b * p[1] * math.cos(ga) + c * p[2] * math.cos(be),
        b * p[1] * math.sin(ga) + c * p[2] * cy,
        c * p[2] * cz,
    )
    atoms = []
    for keys, rows in loops(text):
        for key in (
            "_symmetry_equiv_pos_as_xyz",
            "_space_group_symop_operation_xyz",
        ):
            if key in keys:
                moves = [r[keys.index(key)] for r in rows]
        if "_atom_site_fract_x" not in keys:
            continue
        for r in rows:
            d = dict(zip(keys, r, strict=True))
            if d["_atom_site_fract_x"] in ".?":
                continue
            if d.get("_atom_site_disorder_group", ".") not in (".", "1", "A", "?"):
                continue
            label = d["_atom_site_label"]
            kind = d.get("_atom_site_type_symbol", label)
            kind = re.match("[A-Z][a-z]?", kind).group(0)
            place = [plain(d["_atom_site_fract_" + x]) for x in "xyz"]
            atoms.append((label, kind if kind in RADIUS else kind[0], place))
    begin = next(x for x in atoms if x[0] == first)
    got, bonds, k = [begin], set(), 0
    while k < len(got):
        _, one, p = got[k]
        here = straight(p)
        for (label, kind, q), move in itertools.product(atoms, moves):
            m = moved(move, q)
            near = [u - round(u - v) for u, v in zip(m, p, strict=True)]
            for step in itertools.product((-1, 0, 1), repeat=3):
                w = [u + s for u, s in zip(near, step, strict=True)]
                far = math.dist(straight(w), here)
                metal = one in METALS or kind in METALS
                limit = (1.25 if metal else 1.18) * (RADIUS[one] + RADIUS[kind])
                if not 0.3 < far < limit or one == kind == "H":
                    continue
                if metal and (far > 2.5 and "C" in (one, kind) or "H" in (one, kind)):
                    continue
                known = (
                    n
                    for n, x in enumerate(got)
                    if x[0] == label and math.dist(straight(x[2]), straight(w)) < 0.1
                )
                j = next(known, None)
                if j is None:
                    got.append((label, kind, w))
                    j = len(got) - 1
                bonds.add((min(k, j), max(k, j)))
        k += 1
        if k > 400:
            raise ValueError("the molecule does not end")
    zero = straight(got[0][2])
    out = [
        (n, e, tuple(u - v for u, v in zip(straight(p), zero, strict=True)))
        for n, e, p in got
    ]
    warm = re.search(
        r"_(?:diffrn_ambient|cell_measurement)_temperature\s+(\d\S*)", text
    )
    return plain(warm.group(1)) if warm else None, out, sorted(bonds)


def angle(p, q, r):
    """The angle at q in degrees."""
    u = [a - b for a, b in zip(p, q, strict=True)]
    v = [a - b for a, b in zip(r, q, strict=True)]
    cos = sum(a * b for a, b in zip(u, v, strict=True))
    cos /= math.hypot(*u) * math.hypot(*v)
    return math.degrees(math.acos(max(-1.0, min(1.0, cos))))


def neighbours(bonds):
    out = {}
    for i, j in bonds:
        out.setdefault(i, []).append(j)
        out.setdefault(j, []).append(i)
    return out


def half_angles(atoms, bonds, p, metal):
    """For each group on the phosphorus atom p the half angle of the cone, with the metal moved to 2.28 angstroms. The metal of a free
    phosphine stands where the three groups leave room."""
    near = neighbours(bonds)
    P = atoms[p][2]
    groups = [n for n in near[p] if atoms[n][1] not in METALS]
    if metal is None:
        way = [0.0, 0.0, 0.0]
        for n in groups:
            far = math.dist(P, atoms[n][2])
            way = [
                w + (a - b) / far for w, a, b in zip(way, P, atoms[n][2], strict=True)
            ]
    else:
        way = [a - b for a, b in zip(atoms[metal][2], P, strict=True)]
    long = math.hypot(*way)
    M = tuple(a + FAR * w / long for a, w in zip(P, way, strict=True))
    out = []
    for first in groups:
        group, todo = {first}, [first]
        while todo:
            for n in near[todo.pop()]:
                if n != p and n not in group and atoms[n][1] not in METALS:
                    group.add(n)
                    todo.append(n)
        out.append(
            max(
                angle(atoms[n][2], M, P)
                + math.degrees(math.asin(HYDROGEN / math.dist(M, atoms[n][2])))
                for n in group
                if atoms[n][1] == "H"
            )
        )
    return out


def measured(directory):
    crystals, cones, places = [], [], []
    for record, first in RECORDS.items():
        path = os.path.join(directory, record + ".cif")
        kelvin, atoms, bonds = grow(path, first, MOVES.get(record, ["x,y,z"]))
        near = neighbours(bonds)
        for n, (label, kind, p) in enumerate(atoms):
            row = [record, n, label, kind, *(f"{100 * u:.1f}" for u in p)]
            places.append([*row, " ".join(str(j) for j in sorted(near[n]) if j < n)])
        name = lambda n: atoms[n][0]  # noqa: B023
        metal = 0 if atoms[0][1] in METALS else None
        warm = f"{kelvin:g}" if kelvin else ""
        for n in near[0]:
            far = 100 * math.dist(atoms[n][2], atoms[0][2])
            crystals.append([record, warm, f"{name(0)}-{name(n)}", f"{far:.1f}"])
        for i, j in itertools.combinations(near[0], 2):
            what = f"{name(i)}-{name(0)}-{name(j)}"
            wide = angle(atoms[i][2], atoms[0][2], atoms[j][2])
            crystals.append([record, warm, what, f"{wide:.1f}"])
        for n, (label, kind, _) in enumerate(atoms):
            single = metal is None or sum(atoms[j][1] == "P" for j in near[n]) == 0
            groups = [j for j in near[n] if atoms[j][1] not in METALS]
            arms = record in ("2220887", "2003369", "2009005", "4102096", "4110954")
            if kind == "P" and single and len(groups) == 3 and not arms:
                halves = half_angles(atoms, bonds, n, metal)
                whole = 2 / 3 * sum(halves)
                cones.append(
                    [record, label, *(f"{h:.1f}" for h in halves), f"{whole:.1f}"]
                )
    return {
        "crystals.csv": (
            ["record", "temperature_K", "between", "pm_or_degrees"],
            crystals,
        ),
        "cones.csv": (
            ["record", "phosphorus", "half1", "half2", "half3", "cone"],
            cones,
        ),
        "atoms.csv": (
            ["record", "n", "label", "kind", "x", "y", "z", "bonded"],
            places,
        ),
    }


def rows_of(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check():
    """What must hold between the numbers, without the network."""
    table = {r["phosphine"]: r for r in rows_of("phosphines.csv")}
    if len(table) != 16:
        fault("phosphines.csv does not have 16 rows")
    for r in table.values():
        if not 2050 < float(r["tep"]) < 2120:
            fault(f"{r['phosphine']}: the parameter is out of its range")
        if r["cone"] and not 80 < float(r["cone"]) < 220:
            fault(f"{r['phosphine']}: the angle is out of its range")
    share = lambda t: (1 - math.cos(math.radians(t / 2))) / 2
    for r in rows_of("holds.csv"):
        whole = int(r["held"]) * share(float(table[r["phosphine"]]["cone"]))
        if not 0.9 < whole < 1.1:
            fault(
                f"{r['phosphine']}: {r['held']} of them fill {whole:.2f} of the sphere"
            )
    if any(not 2049 < float(r["tep"]) < 2053 for r in rows_of("carbenes.csv")):
        fault("carbenes.csv: a parameter is out of its range")
    pressed = {r["ligand"]: r for r in rows_of("pressed.csv")}
    lift = [float(r["mean"]) for r in pressed.values()]
    if lift != sorted(lift, reverse=True):
        fault("pressed.csv: the rows are not in the order of the mean")
    for r in rows_of("cones.csv"):
        halves = [float(r[k]) for k in ("half1", "half2", "half3")]
        if abs(2 / 3 * sum(halves) - float(r["cone"])) > 0.1:
            fault(f"{r['record']}: the cone is not two thirds of the sum")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = [line.split() for line in f]
    for want, name in sums:
        if name.endswith(".cif"):
            continue
        with open(os.path.join(HERE, name), "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want:
                fault(f"{name}: not the file of SHA256SUMS")


def fetch(directory):
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for line in f:
            total, name = line.split()
            want[name] = total
    for record in RECORDS:
        path = os.path.join(directory, record + ".cif")
        for _ in range(6):
            if os.path.exists(path) and os.path.getsize(path):
                break
            ask = urllib.request.Request(
                URL.format(record), headers={"User-Agent": "handbook-reader"}
            )
            with (
                urllib.request.urlopen(ask, timeout=60) as reply,
                open(path, "wb") as f,
            ):
                f.write(reply.read())
            time.sleep(5)
        with open(path, "rb") as f:
            total = hashlib.sha256(f.read()).hexdigest()
        if want.get(record + ".cif") != total:
            fault(f"{record}: another file than on 2026-12-28, {total}")


def main(words):
    if words == ["--check"]:
        check()
    else:
        write = words[:1] == ["--write"]
        directory = words[-1]
        fetch(directory)
        for name, (keys, rows) in measured(directory).items():
            path = os.path.join(HERE, "extract", name)
            if write:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    csv.writer(f, lineterminator="\n").writerows([keys, *rows])
            elif [list(r.values()) for r in rows_of(name)] != [
                [str(v) for v in r] for r in rows
            ]:
                fault(f"{name}: not what the records give")
        check()
    print("phosphine-map:", "faults" if faults else "no faults")
    return bool(faults)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
