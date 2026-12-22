"""Fetch the source of the data set dipoles-1967 and check the numbers.

R. D. Nelson, D. R. Lide and A. A. Maryott, Selected Values of Electric Dipole Moments for Molecules in the Gas Phase,
NSRDS-NBS 10, National Bureau of Standards, 1967, doi:10.6028/NBS.NSRDS.10, Table 1.

usage:
  python3 -I fetch.py DIR       download the report to DIR and compare all values (needs pdftotext)
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-22.
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME, URL = "nbsnsrds10.pdf", "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds10.pdf"
BEFORE = 8                                                   # pages of the file before the printed page 1

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "dipoles.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows()
    count = {q: sum(r["quality"] == q for r in table) for q in "ABCDS"}
    if count != {"A": 18, "B": 10, "C": 2, "D": 2, "S": 8} or len({r["formula"] for r in table}) != 40:
        fault(f"{len(table)} rows with the letters {count}")
    for r in table:
        if (float(r["dipole_D"]) == 0) != (r["quality"] == "S") or not 0 <= float(r["dipole_D"]) < 3:
            fault(f"{r['formula']}: {r['dipole_D']} D with the letter {r['quality']}")
    mu = {r["formula"]: float(r["dipole_D"]) for r in table}
    # The main results of the lab: chlorine loses more of its arrows than fluorine, and two columns fall while one rises.
    if not mu["CH2F2"] / mu["CH3F"] > 1 > mu["CH2Cl2"] / mu["CH3Cl"]:
        fault("the two families")
    if not (mu["HF"] > mu["HCl"] > mu["HBr"] > mu["HI"] and mu["NH3"] > mu["PH3"] > mu["AsH3"] > mu["SbH3"]
            and mu["NF3"] < mu["PF3"] < mu["AsF3"]):
        fault("the three columns")
    print(f"{len(table)} molecules, {count['S']} of them with zero")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault("the report is not the file that was read for this data set")
    pages = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    for r in rows():
        value = "0" if r["quality"] == "S" else r["dipole_D"]
        # A second name can stand in brackets, and the text layer lost the zero of benzene.
        number = rf"\(?{re.escape(value)}\)?\s+" if value != "0" else r"(?:0\s+)?"
        line = rf"(?<![\w-]){re.escape(r['name_in_report'])}(?:\s+\([a-z]+\))?\s+{number}\(?{r['quality']}i?\b"
        if not re.search(line, pages[int(r["page"]) + BEFORE - 1], re.I):
            fault(f"{r['formula']}: {r['name_in_report']} {value} {r['quality']} is not on page {r['page']}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
