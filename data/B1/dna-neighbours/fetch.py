"""The ten steps of a DNA double helix, from two pages of the English Wikipedia.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the two pages into FOLDER and look for all values, then check
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://en.wikipedia.org/wiki/"
PAGES = {"Nucleic_acid_thermodynamics": ("dH_kJ_mol", "dS_J_mol_K", "dG37_kJ_mol", "melting_kcal_mol"), "Nucleic_acid_double_helix": ("stacking_kcal_mol",)}
OTHER = str.maketrans("ACGT", "TGCA")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "steps.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    steps = [r for r in rows if r["other_strand"]]
    kinds = {frozenset((a + b, (a + b).translate(OTHER)[::-1])) for a in "ACGT" for b in "ACGT"}
    if {frozenset((r["step"], r["other_strand"])) for r in steps} != kinds or len(steps) != 10 or len(rows) != 12:
        fault("the table does not have the ten kinds of steps and two ends")
    for r in rows:
        if abs(float(r["dH_kJ_mol"]) - 0.31015 * float(r["dS_J_mol_K"]) - float(r["dG37_kJ_mol"])) > 0.07:
            fault(r["step"] + ": the three numbers do not agree at 37 degrees")
    for r in steps:
        strong = sum(c in "GC" for c in r["step"])
        if round(float(r["melting_kcal_mol"]) - float(r["stacking_kcal_mol"]), 2) != (0.07, -0.23, -0.53)[strong]:
            fault(r["step"] + ": the part of the pairs is not that of the other steps with the same letters")
    print("ten steps and two ends: " + ("not good" if faults else "good"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for page, columns in PAGES.items():
        path = os.path.join(out, page + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(URL + page, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(2)
        with open(path, "rb") as f:
            text = f.read()
        if hashlib.sha256(text).hexdigest() != want.get(page + ".html"):
            print(f"note: {page}.html is not the page of 2026-12-24")
        words = text.decode("utf-8", "replace").replace("\u2212", "-").replace("&#8722;", "-")
        for r in table():
            for column in columns:
                if r[column] and r[column].lstrip("-") not in words:
                    fault(f"{page}: no value {r[column]} for {r['step']}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
