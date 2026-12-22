"""Fetch the source of the data set cod-1538173-ice and check the numbers.

Crystallography Open Database entry 1538173, ordinary ice at 243 K, from A. Goto, T. Hondoh and S. Mae, J. Chem. Phys. 93,
1412-1417 (1990), doi:10.1063/1.459150. The file says that its data are in the public domain.

usage:
  python3 -I fetch.py DIR       download the entry to DIR, take the numbers, compare them with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

Date of the first download: 2026-12-22, from the mirror in Granada, because the first address did not answer.
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import urllib.request

URLS = ("https://www.crystallography.net/cod/1538173.cif", "https://qiserver.ugr.es/cod/1538173.cif")
ENTRY = "1538173.cif"
HERE = os.path.dirname(os.path.abspath(__file__))
CELL = ("_cell_length_a", "_cell_length_b", "_cell_length_c", "_cell_angle_alpha", "_cell_angle_beta", "_cell_angle_gamma",
        "_cell_volume", "_cell_formula_units_Z")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def take(path):
    """The three files as text: the cell, the atoms, and the 24 moves that make all atoms of the cell from them."""
    with open(path, encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f]
    values = {line.split()[0]: line.split()[1] for line in lines if line.startswith("_cell_") and len(line.split()) == 2}
    moves = lines[lines.index("_symmetry_equiv_pos_as_xyz") + 1:]
    moves = moves[:moves.index("loop_")]
    atoms = [line.split() for line in lines[lines.index("_atom_site_U_iso_or_equiv") + 1:] if len(line.split()) == 7]
    return {
        "cell.csv": "\n".join(["name,value"] + [f"{name},{values[name]}" for name in CELL]) + "\n",
        "atoms.csv": "\n".join(["label,x,y,z,occupancy"] + [",".join([a[0], *a[2:6]]) for a in atoms]) + "\n",
        "moves.csv": "\n".join(["x;y;z"] + [m.replace(",", ";") for m in moves]) + "\n",
    }


def number(term, place):
    """One coordinate of a move, as -x+y or -z+1/2, at the place (x, y, z)."""
    total, sign, part = 0.0, 1, ""
    for ch in term + "+":
        if ch in "+-":
            if part:
                top, _, low = part.partition("/")
                total += sign * (place["xyz".index(part)] if part in "xyz" else float(top) / float(low or 1))
            sign, part = (1 if ch == "+" else -1), ""
        else:
            part += ch
    return total


def rows(name, delimiter=","):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def check():
    cell = {r["name"]: float(r["value"]) for r in rows("cell.csv")}
    a, c, gamma = cell["_cell_length_a"], cell["_cell_length_c"], math.radians(cell["_cell_angle_gamma"])
    if abs(a * a * c * math.sin(gamma) - cell["_cell_volume"]) > 0.001:
        fault("the volume of the cell does not follow from its edges and its angle")
    first = next(tuple(float(r[k]) for k in "xyz") for r in rows("atoms.csv") if r["label"] == "O1")
    first = (1 / 3, 2 / 3, first[2])                                          # 0.3333 and 0.6667 stand for the thirds
    all_o = {tuple(round(number(m[k], first) % 1, 6) % 1 for k in "xyz") for m in rows("moves.csv", ";")}
    if len(all_o) != 4:
        fault(f"{len(all_o)} oxygen atoms in the cell, want 4")
    far = []
    for o, step in itertools.product(all_o, itertools.product((-1, 0, 1), repeat=3)):
        x, y, z = (p + s - q for p, s, q in zip(o, step, first, strict=True))
        far.append(math.sqrt(a * a * (x * x + y * y + 2 * x * y * math.cos(gamma)) + (c * z) ** 2))
    near = [f"{d:.3f}" for d in sorted(far)[1:6]]
    if near[:4] != ["2.755", "2.755", "2.755", "2.765"] or float(near[4]) < 4:
        fault(f"the neighbours of an oxygen atom are at {near}")
    print(f"{len(all_o)} oxygen atoms in the cell; the neighbours of one are at {', '.join(near)} angstrom")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, ENTRY)
    for url in URLS:
        if os.path.exists(path):
            break
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "handbook-data-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r:
                got = r.read()
            with open(path, "wb") as f:
                f.write(got)
        except OSError as e:
            print(f"note: {url} did not answer: {e}")
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(ENTRY):
        print("note: the entry is not the file of 2026-12-22; the numbers count")
    for name, text in take(path).items():
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the entry has")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
