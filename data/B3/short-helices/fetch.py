"""The measured values of 21 short helices of DNA, from Table 1 of Yushin and others 2023.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the page of the article into FOLDER, look for its licence and the name of the table, then check

The table is a picture on the page, so the numbers were typed, twice.
"""

import csv
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10777287/"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "helices.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    if len(rows) != 21 or len({r["sequence"] for r in rows}) != 21:
        fault("the table does not have 21 helices")
    for r in rows:
        name, h, s, g, t = r["sequence"], *(float(r[k]) for k in ("dH_kcal_mol", "dS_cal_mol_K", "dG37_kcal_mol", "Tm_C"))
        if set(name) - set("ACGT"):
            fault(name + ": a letter that is not one of the four")
        if abs(h - 0.31015 * s - g) > 0.25:
            fault(name + ": the three numbers do not agree at 37 degrees")
        # all melting temperatures follow from the two other columns with ln(2.5e-6), as for 10 micromole of two strands in a litre
        if abs(1000 * h / (s + 1.987 * math.log(2.5e-6)) - 273.15 - t) > 1.5:
            fault(name + ": the melting temperature does not follow from the two other columns")
    print("21 short helices: " + ("not good" if faults else "good"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "PMC10777287.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    for words in ("Creative Commons Attribution 4.0 License", "VJGB-23-93", "weighted histogram"):
        if words not in text:
            fault("the page does not have the words " + words)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
