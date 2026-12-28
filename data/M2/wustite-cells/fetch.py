"""Fetch the seven records of the data set wustite-cells and check the numbers.

Crystallography Open Database, entries 1011163 to 1011169, after E. R. Jette and F. Foote, 1933. Each record is a text file.
We take the share of iron for one oxygen, the edge of the cell and the measured density.

usage:
  python3 -I fetch.py DIR           download the records to DIR, take the numbers, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/cells.csv

Date of the first download: 2026-12-28. The host answers slowly, and the program waits six seconds between two files.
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
RECORDS = ("1011163", "1011164", "1011165", "1011166", "1011167", "1011168", "1011169")
FE, O = 55.845, 15.999
GRAM = 0.602214076                                                        # units of mass in 1 g, for one cubic angstrom in cm3
# density in g/cm3 with places of iron empty, and with oxygen added
WANT = {"1011163": (5.659, 6.212), "1011164": (5.680, 6.187), "1011165": (5.707, 6.143), "1011166": (5.721, 6.138), "1011167": (5.742, 6.083), "1011168": (5.737, 6.077), "1011169": (5.870, 5.870)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "cells.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def value(text, tag):
    """The value behind a tag of the record, without quotes, or an empty text."""
    found = re.search(rf"^{tag}\s+(.+)$", text, re.MULTILINE)
    return found.group(1).strip().strip("'") if found else ""


def take(folder):
    out = [["record", "iron_per_oxygen", "edge_angstrom", "density_measured", "note"]]
    for record in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="utf-8") as f:
            text = f.read()
        iron = re.fullmatch(r"Fe([\d.]*) O", value(text, "_chemical_formula_sum")).group(1) or "1"
        out.append([record, iron, value(text, "_cell_length_a"), value(text, "_exptl_crystal_density_meas"), "not a sample" if iron == "1" else "sample"])
    return "\n".join(",".join(r) for r in out) + "\n"


def check():
    for r in rows():
        iron, volume = float(r["iron_per_oxygen"]), float(r["edge_angstrom"]) ** 3
        gaps = 4 * (iron * FE + O) / GRAM / volume
        added = 4 * (FE + O / iron) / GRAM / volume
        if abs(gaps - WANT[r["record"]][0]) > 0.0006 or abs(added - WANT[r["record"]][1]) > 0.0006:
            fault(f"{r['record']}: {gaps:.3f} and {added:.3f}, want {WANT[r['record']]}")
        print(f"{r['record']}: Fe{iron:.3f}O, edge {r['edge_angstrom']}, measured {r['density_measured']}, places empty {gaps:.3f}, oxygen added {added:.3f}")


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
    text, path = take(out), os.path.join(HERE, "extract", "cells.csv")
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
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
