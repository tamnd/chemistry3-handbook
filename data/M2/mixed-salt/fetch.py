"""Fetch the thirteen records of the data set mixed-salt and check the numbers.

Crystallography Open Database: eleven crystals from NaCl to KCl after D. Walker and others, 2004, and two crystals of the row
from KCl to RbCl after M. Ahtee, 1969. Each record is a text file. We take the formula, the edge and the temperature.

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
RECORDS = ("9003308", "9003304", "9003264", "9003259", "9003221", "9003216", "9003183", "9003178", "9003144", "9003141", "9003112", "9009741", "9009736")
# how far the edge lies above the straight line between the two ends, in pm
WANT = {"9003308": 0.0, "9003304": 0.94, "9003264": 1.71, "9003259": 2.24, "9003221": 2.54, "9003216": 2.64, "9003183": 2.53, "9003178": 2.25, "9003144": 2.56, "9003141": 1.16, "9003112": 0.0, "9009741": 0.41, "9009736": 0.0}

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
    out = [["record", "row", "share", "edge_angstrom", "kelvin"]]
    for record in RECORDS:
        with open(os.path.join(folder, record + ".cif"), encoding="utf-8") as f:
            text = f.read()
        parts = {e: float(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)([\d.]*)", value(text, "_chemical_formula_sum"))}
        row = "KCl-RbCl" if "Rb" in parts else "NaCl-KCl"
        share = parts.get("Rb" if "Rb" in parts else "K", 0)
        out.append([record, row, f"{share:g}", value(text, "_cell_length_a"), value(text, "_diffrn_ambient_temperature")])
    return "\n".join(",".join(r) for r in out) + "\n"


def check():
    ends = {r["record"]: float(r["edge_angstrom"]) for r in rows()}
    for r in rows():
        low, high = ("9003308", "9003112") if r["row"] == "NaCl-KCl" else ("9003112", "9009736")
        share, edge = float(r["share"]), float(r["edge_angstrom"])
        above = 100 * (edge - ends[low] - share * (ends[high] - ends[low]))
        if abs(above - WANT[r["record"]]) > 0.006:
            fault(f"{r['record']}: {above:.2f} pm above the line, want {WANT[r['record']]}")
        print(f"{r['record']}: {r['row']}, share {share:g}, edge {edge:.4f}, {above:+.2f} pm above the straight line")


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
