#!/usr/bin/env python3
"""Two kinds of grains of latex in salt water, and how fast they clump: get the source and check the numbers.

usage:
  python fetch.py           get the files of the source, check their sums and compare them with extract/
  python fetch.py --check   check extract/ without the network

The files come from one version of a Zenodo record, so they cannot change. Their sums stand in SHA256SUMS.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://zenodo.org/records/3827096/files/"
# name of the file, quantity, salt, column of the concentration, column of the value, factor to mol/L
FILES = (
    ("Fig1b_AmidineExp.txt", "stability ratio", "NaCl", 1, 0, 1.0),
    ("Fig1a_AmidineExp.txt", "mobility", "NaCl", 1, 0, 1.0),
    ("Fig2d_K3Exp.txt", "stability ratio", "K3Fe(CN)6", 1, 0, 1.0),
    ("Fig2c_K3Exp.txt", "mobility", "K3Fe(CN)6", 1, 0, 1.0),
    ("Fig2d_K4Exp.txt", "stability ratio", "K4Fe(CN)6", 1, 0, 1.0),
    ("Fig2c_K4Exp.txt", "mobility", "K4Fe(CN)6", 1, 0, 1.0),
)
# the second latex, with a minus charge
SULFATE = (
    ("Fig1b_SulfateExp.txt", "stability ratio", "NaCl", 1, 0, 1.0),
    ("Fig1a_SulfateExp.txt", "mobility", "NaCl", 1, 0, 1.0),
)
TABLES = (("amidine.csv", FILES), ("sulfate.csv", SULFATE))


def table(file):
    with open(
        os.path.join(HERE, "extract", file), newline="", encoding="utf-8"
    ) as f:
        return [
            (r["quantity"], r["salt"], float(r["concentration"]), float(r["value"]))
            for r in csv.DictReader(f)
        ]


def rows(text, quantity, salt, ic, iv, factor):
    """The points of one file of the source, in rising order of the concentration."""
    out = []
    for line in text.splitlines()[1:]:
        part = line.split()
        if len(part) >= 2:
            out.append(
                (
                    quantity,
                    salt,
                    float(f"{float(part[ic]) * factor:.6g}"),
                    float(part[iv]),
                )
            )
    return sorted(out)


def fetch():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {
            line.split("  ", 1)[1].strip(): line.split("  ", 1)[0]
            for line in f
            if line.strip()
        }
    faults = 0
    for file, sources in TABLES:
        found = []
        for name, *rest in sources:
            with urllib.request.urlopen(URL + name, timeout=60) as answer:
                data = answer.read()
            if hashlib.sha256(data).hexdigest() != sums[name]:
                print("fault: another sum than in SHA256SUMS:", name)
                return 1
            found += rows(data.decode("utf-8", "replace"), *rest)
        same = found == table(file)
        print(
            file,
            "same numbers as in extract"
            if same
            else "fault: other numbers than in extract",
        )
        faults += not same
    return 1 if faults else 0


def check():
    faults = 0
    for file, sources in TABLES:
        for name, quantity, salt, *_ in sources:
            points = [
                (c, v) for q, s, c, v in table(file) if (q, s) == (quantity, salt)
            ]
            if not points or points != sorted(points) or points[0][0] <= 0:
                faults += 1
                print("fault: no points or a wrong order", name)
                continue
            if quantity == "stability ratio" and min(v for _, v in points) < 0.5:
                faults += 1
                print("fault: a stability ratio far below 1", name)
            print(
                f"{file}, {salt}, {quantity}: {len(points)} points from {points[0][0]:g} to {points[-1][0]:g} mol/L, "
                f"values from {min(v for _, v in points):g} to {max(v for _, v in points):g}"
            )
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)
