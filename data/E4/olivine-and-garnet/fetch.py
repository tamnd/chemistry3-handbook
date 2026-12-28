#!/usr/bin/env python3
"""Cells, places of atoms and distances in five olivines and two garnets of E4, computed from records of the Crystallography Open Database.

usage:
  python3 -I fetch.py DIR           download the records to DIR (or use those that are there), compute, compare with extract/
  python3 -I fetch.py --write DIR   the same, and write the files of extract/
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

For each record the program puts all atoms into the cell with the symmetry operations of the record. Around each kind of seat it looks
for the nearest oxygen atoms and gives the shortest, the longest and the mean distance. All cells here have right angles.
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
# record, solid, iron in percent of the seats M, seats as (name, first letters of the sites, neighbours)
OLIVINE = (("M1", "1", 6), ("M2", "2", 6), ("T", "Si", 4))
RECORDS = [("9016385", "olivine", 0, OLIVINE), ("9000166", "olivine", 10, OLIVINE), ("9000315", "olivine", 29, OLIVINE),
           ("9000167", "olivine", 46, OLIVINE), ("1000064", "olivine", 100, OLIVINE),
           ("9000435", "pyrope", "", (("X", "Mg", 8), ("Y", "Al", 6), ("T", "Si", 4))),
           ("9000439", "grossular", "", (("X", "Ca", 8), ("Y", "Al", 6), ("T", "Si", 4)))]
HEAD = {"cells.csv": ["record", "solid", "iron_percent", "a_pm", "b_pm", "c_pm", "volume_nm3"],
        "seats.csv": ["record", "solid", "iron_percent", "seat", "neighbours", "shortest_pm", "longest_pm", "mean_pm", "next_pm"],
        "places.csv": ["record", "site", "x", "y", "z"]}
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


def sites(text):
    """The rows of the table of places as (label, x, y, z), each place once."""
    out = {}
    for head, body in loops(text):
        if "_atom_site_fract_x" in head:
            for r in body:
                w = r.split()
                p = tuple(exact(number(w[head.index("_atom_site_fract_" + k)])) for k in "xyz")
                if p not in out.values():
                    out[w[head.index("_atom_site_label")]] = p
    return out


def compute(folder):
    out = {name: [] for name in HEAD}
    for record, solid, iron, seats in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="latin-1") as f:
            text = f.read()
        if any(field(text, "cell_angle_" + k) != 90 for k in ("alpha", "beta", "gamma")):
            fault(f"{record}: an angle is not 90 degrees")
        edge = [100 * field(text, "cell_length_" + k) for k in "abc"]
        out["cells.csv"].append([record, solid, iron, *(f"{e:.2f}" for e in edge), f"{math.prod(edge) / 1e9:.5f}"])
        oxygen = [q for n, q in atoms(text) if n == "O"]
        places = sites(text)
        if record == "9000166":
            out["places.csv"] = [[record, label, *(f"{v:.5f}" for v in p)] for label, p in places.items()]
        for seat, mark, count in seats:
            p = next(p for label, p in places.items() if label.startswith(mark) or label.endswith(mark) and label[0] in "MF")
            d = sorted(math.dist([(q[i] + s[i]) * edge[i] for i in range(3)], [p[i] * edge[i] for i in range(3)])
                       for q in oxygen for s in itertools.product((-2, -1, 0, 1, 2), repeat=3))
            if d[count] < 1.15 * d[count - 1]:
                fault(f"{record} {seat}: the neighbours are not {count}, the next one is at {d[count]:.1f} pm")
            out["seats.csv"].append([record, solid, iron, seat, count, f"{d[0]:.1f}", f"{d[count - 1]:.1f}", f"{sum(d[:count]) / count:.1f}", f"{d[count]:.1f}"])
    return out


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The numbers that the chapter prints."""
    mean = {(r["record"], r["seat"]): float(r["mean_pm"]) for r in rows("seats.csv")}
    room = {r["record"]: float(r["volume_nm3"]) for r in rows("cells.csv")}
    first, last = (0.5 * (mean[k, "M1"] + mean[k, "M2"]) for k in ("9016385", "1000064"))
    silicon = [mean[r, "T"] for r, s, *_ in RECORDS if s == "olivine"]
    print(f"  olivine, metal to oxygen: {first:.1f} to {last:.1f} pm, silicon to oxygen {min(silicon):.1f} to {max(silicon):.1f} pm")
    print(f"  the cell grows by {100 * (room['1000064'] / room['9016385'] - 1):.1f} percent")
    print(f"  garnet, large seat: {mean['9000435', 'X']} to {mean['9000439', 'X']} pm, silicon {mean['9000435', 'T']} and {mean['9000439', 'T']} pm")
    for name, ok in (("the way of the metal", 5.4 < last - first < 6.0), ("silicon", max(silicon) - min(silicon) < 0.5),
                     ("the cell", 6.0 < 100 * (room["1000064"] / room["9016385"] - 1) < 6.3),
                     ("garnet", 13.4 < mean["9000439", "X"] - mean["9000435", "X"] < 14.0)):
        if not ok:
            fault(f"{name}: not the number of the text")
    if [r["record"] for r in rows("cells.csv")] != [r[0] for r in RECORDS]:
        fault("the records of extract/cells.csv are not those of the program")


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
        for name, table in compute(args[0]).items():
            out = io.StringIO()
            w = csv.writer(out, lineterminator="\n")
            w.writerow(HEAD[name])
            w.writerows(table)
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
