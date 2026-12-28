"""Fetch the six records of the data set six-records and check the numbers.

Crystallography Open Database, entries 9003308 (salt), 9004141 (rutile), 1526860 (quartz), 3500015 (sucrose), 2104857 (aspirin)
and 9009767 (wuestite). Each record is a text file. We take its cell, its list of atoms and its list of moves.

usage:
  python3 -I fetch.py DIR           download the records to DIR, take the numbers, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

The file extract/groups.csv has the counts of 2026-12-28. The database grows, so nobody can fetch the same counts again.
Date of the first download: 2026-12-28. The host answers slowly, and the program waits six seconds between two files.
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
RECORDS = {"9003308": "salt", "9004141": "rutile", "1526860": "quartz", "3500015": "sucrose", "2104857": "aspirin", "9009767": "wuestite"}
CELL = ("a", "b", "c", "alpha", "beta", "gamma")
MASS = {"Na": 22.990, "Cl": 35.45, "Ti": 47.867, "O": 15.999, "Si": 28.085, "C": 12.011, "H": 1.008, "Fe": 55.845}
GRAM = 0.602214076                                                        # units of mass in 1 g, for one cubic angstrom in cm3
# atoms in the cell, general places, density in g/cm3
WANT = {"salt": ({"Na": 4, "Cl": 4}, 192, 2.164), "rutile": ({"Ti": 2, "O": 4}, 16, 4.250), "quartz": ({"Si": 3, "O": 6}, 6, 2.664),
        "sucrose": ({"C": 24, "H": 44, "O": 22}, 2, 1.573), "aspirin": ({"C": 36, "H": 32, "O": 16}, 4, 1.394),
        "wuestite": ({"Fe": 3.70, "O": 4}, 192, 5.627)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def number(text):
    """7.789(8) is 7.789, and the last digit is uncertain by 8."""
    return re.sub(r"\(\d+\)", "", text)


def third(text):
    """A place such as 0.33333 stands for one third."""
    v = float(text)
    return round(v * 24) / 24 if abs(v * 24 - round(v * 24)) < 2e-3 else v


def loop(lines, first):
    """The rows of the loop_ that has a column with this name, as dicts."""
    at = next(i for i, line in enumerate(lines) if line.split()[:1] == [first])
    while not lines[at].startswith("loop_"):
        at -= 1
    names, out, at = [], [], at + 1
    while lines[at].startswith("_"):
        names.append(lines[at].split()[0])
        at += 1
    while at < len(lines) and lines[at].strip() and not lines[at].startswith(("_", "loop_", "#")):
        row = [lines[at].strip().strip("'")] if len(names) == 1 else lines[at].split()
        out.append(dict(zip(names, row, strict=True)) if len(row) == len(names) else {first: lines[at].strip()})
        at += 1
    return out


def take(folder):
    """The three files as text."""
    cells, atoms, moves = [["record", "name", "symbol", *CELL, "z"]], [["record", "label", "element", "x", "y", "z", "occupancy"]], [["record", "x", "y", "z"]]
    for record, name in RECORDS.items():
        with open(os.path.join(folder, record + ".cif"), encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f]
        one = {line.split()[0]: line.split(None, 1)[1].strip().strip("'") for line in lines if line.startswith("_") and len(line.split(None, 1)) == 2}
        edges = [number(one[f"_cell_{'length' if k in 'abc' else 'angle'}_{k}"]) for k in CELL]
        cells.append([record, name, one["_symmetry_space_group_name_H-M"], *edges, one["_cell_formula_units_Z"]])
        for r in loop(lines, "_atom_site_label"):
            label = r["_atom_site_label"]
            element = r.get("_atom_site_type_symbol") or re.match(r"[A-Z][a-z]?", label).group()
            element = re.match(r"[A-Z][a-z]?", element).group()
            atoms.append([record, label, element, *(number(r[f"_atom_site_fract_{k}"]) for k in "xyz"), number(r.get("_atom_site_occupancy", "1"))])
        key = next(k for k in ("_symmetry_equiv_pos_as_xyz", "_space_group_symop_operation_xyz") if k in lines or any(x.split()[:1] == [k] for x in lines))
        for r in loop(lines, key):
            move = re.sub(r"^\d+\s+", "", r[key]).strip("'").replace(" ", "").replace("+X", "X").lower()
            moves.append([record, *move.split(",")])
    return {n: "\n".join(",".join(r) for r in t) + "\n" for n, t in (("cells.csv", cells), ("atoms.csv", atoms), ("moves.csv", moves))}


def term(text, place):
    """One coordinate of a move, as -x+y or 1/2-z, at a place."""
    total = 0.0
    for sign, part in re.findall(r"([+-]?)([xyz]|\d+/\d+|\d+)", text):
        total += (-1 if sign == "-" else 1) * (place["xyz".index(part)] if part in "xyz" else float(part.split("/")[0]) / float((part + "/1").split("/")[1]))
    return total


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cells, atoms, moves = rows("cells.csv"), rows("atoms.csv"), rows("moves.csv")
    for c in cells:
        name = c["name"]
        count, general, density = WANT[name]
        mine = [m for m in moves if m["record"] == c["record"]]
        if len(mine) != general:
            fault(f"{name}: {len(mine)} moves, want {general}")
        got = {}
        for a in (a for a in atoms if a["record"] == c["record"]):
            place = [third(a[k]) for k in "xyz"]
            copies = {tuple(round(term(m[k], place) % 1, 4) % 1 for k in "xyz") for m in mine}
            got[a["element"]] = got.get(a["element"], 0) + len(copies) * float(a["occupancy"])
        if any(abs(got[e] - n) > 1e-6 for e, n in count.items()) or set(got) != set(count):
            fault(f"{name}: the cell holds {got}, want {count}")
        x, y, z = (math.cos(math.radians(float(c[k]))) for k in ("alpha", "beta", "gamma"))
        volume = float(c["a"]) * float(c["b"]) * float(c["c"]) * math.sqrt(1 - x * x - y * y - z * z + 2 * x * y * z)
        rho = sum(MASS[e] * n for e, n in got.items()) / GRAM / volume
        if abs(rho - density) > 0.002:
            fault(f"{name}: density {rho:.3f}, want {density}")
        print(f"{name}: {sum(got.values()):g} atoms from {sum(a['record'] == c['record'] for a in atoms)} lines, {volume:.1f} cubic angstrom, {rho:.3f} g/cm3")
    if sum(int(r["entries"]) for r in rows("groups.csv") if r["group"] == "P21/c") < 150_000:
        fault("the first group of groups.csv is too small")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for record in RECORDS:
        path = os.path.join(out, record + ".cif")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(record), headers={"User-Agent": "handbook-data-fetch"})
            with urllib.request.urlopen(request, timeout=90) as r:
                got = r.read()
            with open(path, "wb") as f:
                f.write(got)
            time.sleep(6)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(record + ".cif"):
                print(f"note: {record} is not the file of 2026-12-28; the numbers count")
    for name, text in take(out).items():
        path = os.path.join(HERE, "extract", name)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the records have")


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
