"""Fetch the crystals of the data set metal-carbon-bonds and compute the distances from metal to carbon.

Records of the Crystallography Open Database: methyllithium in cubes, two alkyls of zinc, one of lead, and one carbonyl for comparison.

usage:
  python3 -I fetch.py DIR           download the records to DIR, compute, compare with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write bonds.csv and cube.csv
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-28. The files association.csv and constants.csv were typed from the sources that CITATION.md names, and
no program writes them.
"""

import csv
import hashlib
import math
import os
import re
import sys
import time
import urllib.request

URL = "https://www.crystallography.net/cod/{}.cif"
HERE = os.path.dirname(os.path.abspath(__file__))
# record, name, metal, farthest distance that counts, in angstroms
RECORDS = (
    ("4066277", "methyllithium with an amine", "Li", 2.5),
    ("1543060", "dimethylzinc", "Zn", 2.2),
    ("1543059", "diethylzinc", "Zn", 2.2),
    ("2202247", "tetramethyllead", "Pb", 2.5),
    ("2103865", "decacarbonyldimanganese", "Mn", 2.2),
)
RADIUS = {"Li": 128, "Zn": 122, "Pb": 146, "Mn": 139, "C": 76}
CUBE = ("C21", "C22", "Li1", "Li2")  # the labels of the first cube
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def plain(word):
    """A number without its error. 0.3333 and 0.6667 are thirds."""
    x = float(re.sub(r"\(\d+\)", "", word))
    for third in (1 / 3, 2 / 3):
        if abs(abs(x) - third) < 0.0001:
            return math.copysign(third, x)
    return x


def moved(term, place):
    """One coordinate of a move of the file, as -x+1/2, at the place (x, y, z)."""
    total = 0.0
    for sign, part in re.findall(r"([+-]?)([xyz]|\d+/\d+|\d+)", term.replace(" ", "")):
        s = -1 if sign == "-" else 1
        if part in "xyz":
            total += s * place["xyz".index(part)]
        else:
            top, _, low = part.partition("/")
            total += s * float(top) / float(low or 1)
    return total


def take(path):
    """The cell, the temperature, the moves and the atoms as (label, kind, place)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()

    def find(key):
        return plain(re.search(re.escape(key) + r"\s+(\S+)", text).group(1))

    cell = [find("_cell_" + k) for k in ("length_a", "length_b", "length_c", "angle_alpha", "angle_beta", "angle_gamma")]
    moves = re.findall(r"^\s*(?:\d+ )?'?([-+xyz\d/ ]+,[-+xyz\d/ ]+,[-+xyz\d/ ]+)'?\s*$", text, re.MULTILINE)
    names = re.search(r"((?:_atom_site_(?!aniso)\w+\s*\n)+)", text)
    keys = names.group(1).split()
    atoms = []
    for line in text[names.end() :].split("\n"):
        part = line.split()
        if len(part) != len(keys):
            break
        r = dict(zip(keys, part, strict=True))
        label = r["_atom_site_label"]
        kind = r.get("_atom_site_type_symbol") or re.match("[A-Z][a-z]?", label).group(0)
        atoms.append((label, re.match("[A-Z][a-z]?", kind).group(0), tuple(plain(r["_atom_site_fract_" + k]) for k in "xyz")))
    warm = re.search(r"_(?:diffrn_ambient|cell_measurement)_temperature\s+(\d\S*)", text)
    return cell, plain(warm.group(1)) if warm else 100.0, moves, atoms  # 2103865 has its 100 K only in the paper


def straight(cell, p):
    """A place in the cell as (x, y, z) in angstroms."""
    a, b, c = cell[:3]
    al, be, ga = (math.radians(w) for w in cell[3:])
    x, y, z = p
    cy = (math.cos(al) - math.cos(be) * math.cos(ga)) / math.sin(ga)
    return (
        a * x + b * y * math.cos(ga) + c * z * math.cos(be),
        b * y * math.sin(ga) + c * z * cy,
        c * z * math.sqrt(1 - math.cos(be) ** 2 - cy**2),
    )


def near(cell, moves, atoms, centre, reach):
    """All atoms within reach angstroms of a place given in angstroms, each once, as (label, kind, place)."""
    out = []
    for label, kind, p in atoms:
        for move in moves:
            q = [moved(t, p) for t in move.split(",")]
            q = [u - math.floor(u) for u in q]
            for i in range(-1, 2):
                for j in range(-1, 2):
                    for k in range(-1, 2):
                        w = straight(cell, (q[0] + i, q[1] + j, q[2] + k))
                        if math.dist(w, centre) < reach and not any(o[0] == label and math.dist(o[2], w) < 0.05 for o in out):
                            out.append((label, kind, w))
    return out


def shells(cell, moves, atoms, metal, reach):
    """For each metal atom of the file its distances to carbon in pm, as (label of metal, label of carbon, distance)."""
    out = []
    for label, kind, p in atoms:
        if kind != metal:
            continue
        p = [u - math.floor(u) for u in p]
        o = straight(cell, p)
        for other, sort, w in near(cell, moves, atoms, o, reach):
            if sort == "C":
                out.append((label, other, 100 * math.dist(o, w)))
    return out


def compute(folder):
    lines = ["record,substance,metal,temperature_K,where,atoms,low_pm,high_pm,sum_of_radii_pm"]
    cube = ["label,kind,x,y,z"]
    for record, name, metal, reach in RECORDS:
        cell, kelvin, moves, atoms = take(os.path.join(folder, record + ".cif"))
        found = shells(cell, moves, atoms, metal, reach)
        total = RADIUS[metal] + RADIUS["C"]
        groups = {}
        for m, c, d in found:
            if record == "4066277":
                where = "to the next cube" if (m, c) in (("Li1", "C23"), ("Li3", "C21")) else ("first cube" if m in CUBE else "second cube")
            elif record == "2103865":
                where = "on the axis" if d < 184 else "beside the axis"
            elif record == "2202247":
                where = "on the axis" if c == "C1" else "the other three"
            else:
                where = "both"
            groups.setdefault(where, []).append(d)
        for where in sorted(groups):
            d = groups[where]
            if where.endswith(" cube") and where != "to the next cube":
                n = 12
            elif where == "to the next cube":
                n = 1
            elif record == "1543060":
                n = 2  # the file has two half sites on each side
            else:
                n = len(d)
            lines.append(f"{record},{name},{metal},{kelvin:g},{where},{n},{min(d):.1f},{max(d):.1f},{total}")
        if record == "4066277":
            by = {label: p for label, _, p in atoms}
            axis = straight(cell, by["C21"])
            high = axis[2]
            o = (axis[0], axis[1], high + 1.5)
            things = near(cell, moves, atoms, o, 4.6)
            core = [t for t in things if t[0] in CUBE]
            mid = tuple(sum(t[2][k] for t in core) / len(core) for k in range(3))
            keep = list(core)
            for t in things:
                if t[1] == "H" and any(u[1] == "C" and math.dist(t[2], u[2]) < 1.2 for u in core):
                    keep.append(t)
                if t[1] == "N" and any(u[1] == "Li" and math.dist(t[2], u[2]) < 2.3 for u in core):
                    keep.append(t)
            for label in ("Li3", "C23"):
                keep.append(min((t for t in near(cell, moves, atoms, mid, 6.0) if t[0] == label), key=lambda t: math.dist(t[2], mid)))
            for label, kind, w in keep:
                cube.append(f"{label},{kind}," + ",".join(f"{100 * (a - b):.1f}" for a, b in zip(w, mid, strict=True)))
    return {"bonds.csv": "\n".join(lines) + "\n", "cube.csv": "\n".join(cube) + "\n"}


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cube = [(r["label"], r["kind"], tuple(float(r[k]) for k in "xyz")) for r in table("cube.csv")]
    core = [a for a in cube if a[0] in CUBE]
    edges = sorted(math.dist(a[2], b[2]) for a in core for b in core if a[1] == "C" and b[1] == "Li")[:12]
    row = next(r for r in table("bonds.csv") if r["where"] == "first cube")
    if len(core) != 8 or abs(edges[0] - float(row["low_pm"])) > 0.15 or abs(edges[-1] - float(row["high_pm"])) > 0.15:
        fault("the edges of the cube do not follow from the places of the atoms")
    for r in table("bonds.csv"):
        if int(r["sum_of_radii_pm"]) != RADIUS[r["metal"]] + RADIUS["C"] or float(r["low_pm"]) > float(r["high_pm"]):
            fault(f"{r['substance']}: the row does not hold together")
    for r in table("association.csv"):
        if not 0.95 < float(r["mean_size"]) < 2.1:
            fault(f"{r['group']} {r['halogen']}: a mean size of {r['mean_size']}")
    for r in table("constants.csv"):
        if not 0 < float(r["constant_as_printed"]) < 1000:
            fault(f"{r['group']} {r['halogen']}: a constant out of range")
    print(f"{len(table('bonds.csv'))} rows of distances, {len(cube)} atoms, {len(table('association.csv'))} counts, {len(table('constants.csv'))} constants")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for record, *_ in RECORDS:
        path = os.path.join(folder, record + ".cif")
        for _ in range(5):
            if os.path.exists(path):
                break
            try:
                with urllib.request.urlopen(urllib.request.Request(URL.format(record), headers={"User-Agent": "handbook-data-fetch"}), timeout=60) as r:
                    got = r.read()
                with open(path, "wb") as f:
                    f.write(got)
            except OSError as e:
                print(f"note: {record} did not answer: {e}")
                time.sleep(5)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(record + ".cif"):
                print(f"note: {record} is not the file of 2026-12-28; the numbers count")
    for name, text in compute(folder).items():
        path = os.path.join(HERE, "extract", name)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the records have")


def main(args):
    write = args[:1] == ["--write"]
    args = args[write:]
    if len(args) != 1:
        sys.exit(__doc__)
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
