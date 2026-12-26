"""Fetch the source of the data set ions-1920 and check the numbers.

F. E. Fowle, "Smithsonian Physical Tables", seventh revised edition, Smithsonian Institution (1920), Tables 422 and 424.

usage:
  python3 -I fetch.py DIR       download the text of the scan to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images (pages 349, 350 and 352), because the text of the scan has faults in the tables.
Date of the first download: 2026-12-23.

The checks:
  * at 18 degrees Celsius the limit of each salt in Table 422 is the sum of its two ions in Table 424;
  * the constant of acetic acid from its four rows is one number.
"""

import csv
import hashlib
import os
import sys
import urllib.request

SOURCE = "smithsonianphys00fowlgoog_djvu.txt"
URL = "https://archive.org/stream/smithsonianphys00fowlgoog/" + SOURCE
HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = {"KCl": ("K+", "Cl-"), "NaCl": ("Na+", "Cl-"), "AgNO3": ("Ag+", "NO3-"), "CH3COONa": ("Na+", "CH3COO-"),
         "NH4Cl": ("NH4+", "Cl-"), "HCl": ("H+", "Cl-"), "HNO3": ("H+", "NO3-"), "CH3COOH": ("H+", "CH3COO-"),
         "NaOH": ("Na+", "OH-"), "NH3": ("NH4+", "OH-")}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    ion = {r["ion"]: float(r["t18"]) for r in table("table-424")}
    rows = [(r["substance"], float(r["c_mmol_L"]), float(r["Lambda_18C"])) for r in table("table-422")]
    limit = {name: value for name, c, value in rows if c == 0}
    worst = 0
    for name, (a, b) in PARTS.items():
        off = limit[name] - ion[a] - ion[b]
        worst = max(worst, abs(off))
        if abs(off) > 1.65:
            fault(f"{name}: the limit is {limit[name]}, and the sum of the ions is {ion[a] + ion[b]:.1f}")
    for name, c, value in rows:
        if c and not value < limit[name]:
            fault(f"{name}: {value} at {c:g} mmol/L is not below the limit")
    k = []
    for name, c, value in rows:
        if name == "CH3COOH" and c:
            part = value / limit[name]
            k.append(c / 1000 * part**2 / (1 - part))
    if not (min(k) > 1.80e-5 and max(k) < 1.87e-5):
        fault("the constant of acetic acid is not one number: " + ", ".join(f"{x:.3g}" for x in k))
    print(f"{len(PARTS)} limits; each is the sum of its ions within {worst:.1f}")
    print("the constant of acetic acid at 18 C: " + ", ".join(f"{x:.3g}" for x in k))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[SOURCE]:
        fault("the source is not the file that was read for this data set; compare the tables by eye")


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
