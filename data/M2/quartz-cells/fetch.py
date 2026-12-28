"""Fetch the seventeen records of the data set quartz-cells and check the numbers.

Crystallography Open Database, entries 9005017 to 9005033: one crystal of quartz, measured by K. Kihara at seventeen temperatures. Each
record is a text file. We take the temperature, the symbol of the group, the two edges and the places of the two atoms.

usage:
  python3 -I fetch.py DIR           download the records to DIR, take the numbers, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/cells.csv

Date of the first download: 2026-12-28. The host is slow and often closes the connection. The program waits twelve seconds between two
files. When a file does not come, run it again: files that are there are not asked for a second time.
"""

import csv
import hashlib
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request

URL = "https://www.crystallography.net/cod/{}.cif"
HERE = os.path.dirname(os.path.abspath(__file__))
RECORDS = [str(n) for n in range(9005017, 9005034)]
HEAD = ["record", "kelvin", "group", "a", "c", "si_x", "o_x", "o_y", "o_z"]
CELL = 3 * (28.085 + 2 * 15.999)                                          # units of mass in one cell of three SiO2
GRAM = 0.602214076                                                        # units of mass in 1 g, for one cubic angstrom in cm3
MOVES = {"P 32 2 1": ("x,y,z", "y,x,2/3-z", "-y,x-y,2/3+z", "-x,-x+y,1/3-z", "-x+y,-x,1/3+z", "x-y,-y,-z")}
MOVES["P 62 2 2"] = (*MOVES["P 32 2 1"], "-x,-y,z", "-y,-x,2/3-z", "y,-x+y,2/3+z", "x,x-y,1/3-z", "x-y,x,1/3+z", "-x+y,y,-z")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def take(folder):
    """The file cells.csv as text."""
    out = [HEAD]
    for record in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="utf-8") as f:
            text = f.read()
        one = dict(re.findall(r"^(_\S+)\s+(\S.*?)\s*$", text, re.MULTILINE))
        atoms = {m[1]: m[2].split() for m in re.finditer(r"^(Si|O)\s+(-?\d\.\d+ -?\d\.\d+ -?\d\.\d+)", text, re.MULTILINE)}
        group = one["_symmetry_space_group_name_H-M"].strip("'")
        out.append([record, f"{float(one['_diffrn_ambient_temperature']):g}", group, one["_cell_length_a"], one["_cell_length_c"], atoms["Si"][0], *atoms["O"]])
    return "\n".join(",".join(r) for r in out) + "\n"


def rows():
    with open(os.path.join(HERE, "extract", "cells.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def third(v):
    """A place such as 0.16667 stands for one sixth."""
    return round(v * 6) / 6 if abs(v * 6 - round(v * 6)) < 1e-4 else v


def term(text, place):
    """One coordinate of a move, as -x+y or 1/3-z, at a place."""
    total = 0.0
    for sign, part in re.findall(r"([+-]?)([xyz]|\d/\d)", text):
        total += (-1 if sign == "-" else 1) * (place["xyz".index(part)] if part in "xyz" else float(part[0]) / float(part[2]))
    return total


def around(row):
    """The four oxygen atoms around silicon, as steps in angstrom, with x along the twofold axis of the tetrahedron and z along the main axis."""
    a, c = float(row["a"]), float(row["c"])
    si, o, out = (float(row["si_x"]), 0.0, 0.0), [third(float(row[k])) for k in ("o_x", "o_y", "o_z")], []
    for move in MOVES[row["group"]]:
        p = [term(part, o) for part in move.split(",")]
        for i in range(-2, 3):
            for j in range(-2, 3):
                for k in range(-2, 3):
                    u, v, w = (q + n - s for q, n, s in zip(p, (i, j, k), si, strict=True))
                    d = (a * (u - v / 2), a * v * math.sqrt(3) / 2, c * w)
                    if math.hypot(*d) < 2 and all(math.dist(d, e) > 1e-3 for e in out):
                        out.append(d)
    return out


def tilt(row):
    """The turn of the tetrahedron about its twofold axis, in degrees. It is zero in the hot form."""
    angles = sorted(math.degrees(math.atan2(d[2], d[1])) % 180 for d in around(row))
    middle = (angles[0] + angles[-1]) / 2 % 90
    return min(middle, 90 - middle)


def check():
    got = rows()
    if [r["record"] for r in got] != RECORDS:
        fault("the records are not the seventeen in their order")
    if [float(r["kelvin"]) for r in got] != sorted(float(r["kelvin"]) for r in got):
        fault("the temperatures do not rise")
    volume = {}
    for r in got:
        a, c, t = float(r["a"]), float(r["c"]), float(r["kelvin"])
        volume[t] = a * a * c * math.sqrt(3) / 2
        four = around(r)
        if len(four) != 4:
            fault(f"{t:g} K: silicon has {len(four)} neighbours, want 4")
        if (r["group"] == "P 62 2 2") != (t > 843) or (tilt(r) < 0.1) != (t > 843):
            fault(f"{t:g} K: the group or the turn does not fit to a change between 838 and 848 K")
        print(f"{t:g} K: {volume[t]:.2f} cubic angstrom, {CELL / GRAM / volume[t]:.3f} g/cm3, turn {tilt(r):.1f} degrees, bonds {min(math.hypot(*d) for d in four):.3f} to "
              f"{max(math.hypot(*d) for d in four):.3f} angstrom")
    for name, value, want in (("from 298 K to the hot form, percent of volume", 100 * (volume[848] / volume[298] - 1), 4.4),
                              ("from 838 to 848 K, percent of volume", 100 * (volume[848] / volume[838] - 1), 0.63),
                              ("from 773 to 848 K, percent of volume", 100 * (volume[848] / volume[773] - 1), 1.75),
                              ("from 848 to 1078 K, percent of volume", 100 * (volume[1078] / volume[848] - 1), -0.04)):
        if abs(value - want) > 0.012 + 0.04 * (want == 4.4):
            fault(f"{name}: {value:.2f}, want {want}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    missing = []
    for record in RECORDS:
        path = os.path.join(out, record + ".cif")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(record), headers={"User-Agent": "handbook-data-fetch"})
            try:
                with urllib.request.urlopen(request, timeout=90) as r:
                    got = r.read()
                with open(path, "wb") as f:
                    f.write(got)
            except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
                print(f"note: {record} did not come ({e})")
                missing.append(record)
            time.sleep(12)
        if os.path.exists(path):
            with open(path, "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != want.get(record + ".cif"):
                    print(f"note: {record} is not the file of 2026-12-28; the numbers count")
    if missing:
        fault(f"{len(missing)} records are missing; run the program again")
        return
    path, text = os.path.join(HERE, "extract", "cells.csv"), take(out)
    if write:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            fault("cells.csv is not what the records have")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
        if not os.path.exists(os.path.join(HERE, "extract", "cells.csv")):
            return 1
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
