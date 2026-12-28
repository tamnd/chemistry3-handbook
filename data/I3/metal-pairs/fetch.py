"""Fetch the crystals of the data set metal-pairs and compute the distances between two metal atoms.

Records of the Crystallography Open Database, each with a pair or a triangle of metal atoms, and one record with a cobalt atom and its
six neighbours. The program takes the cell, the moves and the places of the metal atoms from the file and looks for the nearest pairs.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compute, compare with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the files of extract/ that come from the records
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-28. The files pairs.csv and cobalt-carbon.csv were typed from the sources that they name. In
pairs.csv the column length_pm is compared here with the computed one.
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
# record, metal, longest distance that counts as a pair, in angstroms
RECORDS = (
    ("2103865", "Mn", 3.1),
    ("4344214", "Re", 3.2),
    ("4343761", "Re", 2.4),
    ("2010320", "Cr", 3.4),
    ("2108331", "Cr", 2.6),
    ("1518803", "Mo", 2.4),
    ("4104985", "Mo", 2.4),
    ("1518910", "W", 2.8),
    ("4311114", "W", 2.6),
    ("4323261", "W", 2.6),
    ("2106876", "Co", 2.8),
    ("1507140", "Ru", 3.1),
    ("4343647", "Os", 3.1),
)
COBALT = "4321144"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def plain(word):
    return float(re.sub(r"\(\d+\)", "", word))


def moved(term, place):
    """One coordinate of a move of the file, as -x+1/2, at the place (x, y, z)."""
    total = 0.0
    for sign, part in re.findall(
        r"([+-]?)([xyz]|\d+/\d+|\d+)", term.replace(" ", "").lower()
    ):
        s = -1 if sign == "-" else 1
        if part in "xyz":
            total += s * place["xyz".index(part)]
        else:
            top, _, low = part.partition("/")
            total += s * float(top) / float(low or 1)
    return total


def take(path):
    """What one record has: the cell, the moves and the atoms as (label, kind, place)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    find = lambda key: re.search(re.escape(key) + r"\s+(\S+)", text).group(1)
    cell = [plain(find("_cell_length_" + k)) for k in "abc"]
    cell += [plain(find("_cell_angle_" + k)) for k in ("alpha", "beta", "gamma")]
    term = r"[-+xyzXYZ\d/ ]+"
    moves = re.findall(rf"^(?:\d+ +)?'?({term},{term},{term})'?\s*$", text, re.MULTILINE)
    names = re.search(r"((?:_atom_site_(?!aniso)\w+\s*\n)+)", text)
    keys = names.group(1).split()
    atoms = []
    for line in text[names.end() :].split("\n"):
        part = line.split()
        if len(part) != len(keys):
            break
        row = dict(zip(keys, part, strict=True))
        label = row["_atom_site_label"]
        place = [row["_atom_site_fract_" + k] for k in "xyz"]
        if "?" not in place:
            kind = re.match("[A-Z][a-z]?", label).group(0)
            atoms.append((label, kind, tuple(plain(w) for w in place)))
    return cell, moves or ["x,y,z"], atoms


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


def near(cell, moves, centre, place, most):
    """The distances under most from the centre to all copies of a place, in angstroms."""
    out = set()
    for move in moves:
        q = [moved(t, place) for t in move.split(",")]
        for i in range(-2, 3):
            for j in range(-2, 3):
                for k in range(-2, 3):
                    w = (
                        q[0] + i - centre[0],
                        q[1] + j - centre[1],
                        q[2] + k - centre[2],
                    )
                    far = math.sqrt(sum(u * u for u in straight(cell, w)))
                    if 0.5 < far < most:
                        out.add(round(far, 3))
    return out


def compute(folder):
    lines = ["record,metal,distances_pm"]
    for record, metal, most in RECORDS:
        cell, moves, atoms = take(os.path.join(folder, record + ".cif"))
        metals = [p for label, _, p in atoms if re.match(metal + "(?![a-z])", label)]
        found = set()
        for p in metals:
            for q in metals:
                found |= near(cell, moves, p, q, most)
        words = " ".join(f"{100 * d:.1f}" for d in sorted(found))
        lines.append(f"{record},{metal},{words}")
    cell, _, atoms = take(os.path.join(folder, COBALT + ".cif"))
    centre = next(p for label, _, p in atoms if re.match("Co1?$", label))
    round_it = ["record,atom,distance_pm"]
    for label, _, p in atoms:
        for d in near(cell, ["x,y,z"], centre, p, 2.3):
            round_it.append(f"{COBALT},{label},{100 * d:.1f}")
    return {
        "distances.csv": "\n".join(lines) + "\n",
        "cobalt.csv": "\n".join(round_it) + "\n",
    }


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    computed = {
        r["record"]: [float(w) for w in r["distances_pm"].split()]
        for r in table("distances.csv")
    }
    pairs = table("pairs.csv")
    for r in pairs:
        if r["record"] in computed:
            low = min(computed[r["record"]])
            if abs(low - float(r["length_pm"])) > 0.11:
                fault(f"{r['name']}: {r['length_pm']} pm, and the record has {low}")
        ratio = float(r["length_pm"]) / (2 * float(r["radius_pm"]))
        if abs(ratio - float(r["length_over_two_radii"])) > 0.00051:
            fault(f"{r['name']}: the ratio is {ratio:.3f}")
    for r in table("cobalt-carbon.csv"):
        if abs(4.184 * float(r["kcal_mol"]) - float(r["kJ_mol"])) > 0.51:
            fault(f"{r['form']}, {r['where']}: kcal and kJ do not agree")
    print(f"{len(pairs)} pairs, {len(table('cobalt.csv'))} neighbours of cobalt")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for record in [r[0] for r in RECORDS] + [COBALT]:
        path = os.path.join(folder, record + ".cif")
        for _ in range(5):
            if os.path.exists(path):
                break
            try:
                ask = urllib.request.Request(
                    URL.format(record), headers={"User-Agent": "handbook-data-fetch"}
                )
                with urllib.request.urlopen(ask, timeout=60) as r:
                    got = r.read()
                with open(path, "wb") as f:
                    f.write(got)
            except OSError as e:
                print(f"note: {record} did not answer: {e}")
                time.sleep(5)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(record + ".cif"):
                print(f"note: {record} is not the file of 2026-12-28")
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
