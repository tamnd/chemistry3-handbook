#!/usr/bin/env python3
"""How fast 13 solvents fall apart beside pure iron.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the report into DIR, look for each value in its table, then check

The second form needs the program pdftotext.
Source: Table 2-1 of Gavaskar and others, Design Guidance for Application of Permeable Reactive Barriers, 2000.
Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.clu-in.org/download/contaminantfocus/dnapl/treatment_technologies/final_prb_guidance.pdf"
NAME = "final_prb_guidance.pdf"

faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "half-lives.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows()
    hours = [float(r["half_life_hours"]) for r in table]
    print(f"{len(table)} solvents, from {hours[0]} to {hours[-1]} hours")
    if len(table) != 13 or len({r["solvent"] for r in table}) != 13:
        fault("there should be 13 different solvents")
    if hours != sorted(hours):
        fault("the rows are not in the order of their half-lives")
    # the abstract of Gillham and O'Hannesin: from 0.013 to 20 hours
    if hours[0] != 0.013 or not 19 < hours[-1] <= 20:
        fault("the ends do not fit the abstract of the paper of 1994")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {n: d for d, n in (line.split() for line in f if line.strip())}
    if digest != want.get(NAME):
        fault(f"{NAME} is not the file that we read")
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    for r in rows():
        pattern = r"^\s*" + re.escape(r["line_in_table"]) + r"\s+" + re.escape(r["half_life_hours"]) + r"\(a\)"
        if not re.search(pattern, text, re.MULTILINE):
            fault(f"{r['solvent']}: the value is not in the table")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
