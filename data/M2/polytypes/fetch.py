"""Fetch nine records of crystals with long stacks, write their layers as letters, and check them.

Crystallography Open Database: four records of zinc sulfide and five of cadmium iodide. Each record is a text file. We take the cell,
the atoms and the moves, and keep one kind of layer: sulfur in the first solid, iodine in the second. A layer of atoms at (0, 0) gets
the letter A, one at (1/3, 2/3) the letter B, and one at (2/3, 1/3) the letter C.

usage:
  python3 -I fetch.py DIR           download the records to DIR, take the layers, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

Date of the first download: 2026-12-28. The host answers slowly and breaks off often. The program waits six seconds between two files.
"""

import csv
import hashlib
import os
import re
import sys
import time
import urllib.request

URL = "https://www.crystallography.net/cod/{}.cif"
HERE = os.path.dirname(os.path.abspath(__file__))
RECORDS = {"2310812": "ZnS", "2310815": "ZnS", "2310813": "ZnS", "2310814": "ZnS",
           "8103827": "CdI2", "2106203": "CdI2", "2106204": "CdI2", "2106205": "CdI2", "2106999": "CdI2"}
KEEP = {"ZnS": "S", "CdI2": "I"}
COUNT = {"2310812": 16, "2310815": 20, "2310813": 48, "2310814": 60, "8103827": 12, "2106203": 14, "2106204": 16, "2106205": 20, "2106999": 30}
STEP = {"ZnS": 313.0, "CdI2": 341.75}                       # the height of one layer in pm
LETTER = {(0, 0): "A", (1, 2): "B", (2, 1): "C"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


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
        row = [lines[at].strip()] if len(names) == 1 else lines[at].split()
        out.append(dict(zip(names, row, strict=True)))
        at += 1
    return out


def term(text, place):
    """One coordinate of a move, as -x+y+1/3, at a place."""
    total = 0.0
    for sign, part in re.findall(r"([+-]?)([xyz]|\d+/\d+|\d+)", text):
        total += (-1 if sign == "-" else 1) * (place["xyz".index(part)] if part in "xyz" else float(part.split("/")[0]) / float((part + "/1").split("/")[1]))
    return total


def take(folder):
    """The two files as text."""
    records, layers = [["record", "solid", "symbol", "a_pm", "c_pm", "layers"]], [["record", "layer", "height", "letter"]]
    for record, solid in RECORDS.items():
        with open(os.path.join(folder, record + ".cif"), encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f]
        one = {line.split()[0]: line.split(None, 1)[1].strip().strip("'") for line in lines if line.startswith("_") and len(line.split(None, 1)) == 2}
        moves = [next(iter(r.values())).strip("'").replace(" ", "").lower().split(",") for r in loop(lines, "_symmetry_equiv_pos_as_xyz")]
        found = {}
        for r in loop(lines, "_atom_site_label"):
            if re.match(r"[A-Z][a-z]?", r["_atom_site_label"]).group() != KEEP[solid]:
                continue
            place = [float(r[f"_atom_site_fract_{k}"]) for k in "xyz"]
            place[:2] = [round(3 * v) / 3 for v in place[:2]]
            for m in moves:
                x, y, z = (term(t, place) for t in m)
                found[round(z % 1, 3) % 1] = LETTER[round(3 * x) % 3, round(3 * y) % 3]
        rows = sorted(found.items())
        a, c = (round(100 * float(re.sub(r"\(\d+\)", "", one[f"_cell_length_{k}"])), 1) for k in "ac")
        records.append([record, solid, one["_symmetry_space_group_name_H-M"].replace(" :H", ""), f"{a:g}", f"{c:g}", str(len(rows))])
        layers += [[record, str(i), f"{z:.3f}", w] for i, (z, w) in enumerate(rows, 1)]
    return {n: "\n".join(",".join(r) for r in t) + "\n" for n, t in (("records.csv", records), ("layers.csv", layers))}


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for r in rows("records.csv"):
        mine = [x for x in rows("layers.csv") if x["record"] == r["record"]]
        word, n = "".join(x["letter"] for x in mine), len(mine)
        if n != COUNT[r["record"]] or n != int(r["layers"]):
            fault(f"{r['record']}: {n} layers")
        if any(word[i] == word[i - 1] for i in range(n)):
            fault(f"{r['record']}: two equal letters are neighbours")
        steps = [(float(mine[i]["height"]) - float(mine[i - 1]["height"])) % 1 * n for i in range(n)]
        if max(steps) > 1.05 or min(steps) < 0.95:
            fault(f"{r['record']}: the layers are not evenly spaced")
        if abs(float(r["c_pm"]) / n - STEP[r["solid"]]) > 0.3:
            fault(f"{r['record']}: {float(r['c_pm']) / n:.2f} pm for one layer")
        marks = "".join("h" if word[i - 1] == word[(i + 1) % n] else "c" for i in range(n))
        print(f"{r['record']} {r['solid']:5}{n:3} layers of {float(r['c_pm']) / n:.1f} pm, {marks.count('h')} h, {word}")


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
