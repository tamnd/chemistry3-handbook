"""Fetch the source of the data set oxides-and-sulfides and check the numbers.

R. A. Robie and B. S. Hemingway, "Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5
Pascals) Pressure and at Higher Temperatures", U.S. Geological Survey Bulletin 2131 (1995).

usage:
  python3 -I fetch.py DIR       download the report (22 MB) to DIR and check that it is the file that was read, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the download: 2026-12-28.

The checks:
  * the two readings are the same;
  * the report prints log10 K beside the Gibbs energy of formation; each row must give the same number from both;
  * the ladder of Chapter 2 of Volume E4, in kJ for one mole of oxygen atoms, and its trades with FeS are printed.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL, NAME = "https://pubs.usgs.gov/bul/2131/report.pdf", "report.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.31451                               # J/(mol K), the value of the report
TRADES = {"HgO": "HgS", "Cu2O": "Cu2S", "PbO": "PbS", "ZnO": "ZnS", "NiO": "NiS", "MnO": "MnS", "CaO": "CaS", "MgO": "MgS"}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def worst(rows, energy, warm):
    """How well log K follows from the Gibbs energy, in units of the rounding."""
    top = 0
    for r in rows:
        one = R * float(r[warm] if warm else 298.15) * math.log(10) / 1000
        off = abs(-float(r[energy]) / one - float(r["log10_Kf"])) / (0.05 / one + 0.005)
        top = max(top, off)
        if off > 2:
            fault(f"{r['mineral']}: log K of the report does not follow from the Gibbs energy")
    return top


def check():
    rows, hot = table("extract/energies.csv"), table("extract/hot.csv")
    if rows != table("typed-again/energies.csv"):
        fault("the two readings are not the same")
    print(f"{len(rows)} rows at 298.15 K; log K follows from the Gibbs energy within {worst(rows, 'dfG298_kJ_per_mol', ''):.1f} times the rounding")
    print(f"{len(hot)} rows for the hot reaction; the same within {worst(hot, 'dfG_kJ_per_mol', 'T_K'):.1f} times the rounding")
    g = {r["formula"]: float(r["dfG298_kJ_per_mol"]) for r in rows}
    ladder = sorted((float(r["dfG298_kJ_per_mol"]) / int(r["oxygen_atoms"]), r["formula"]) for r in rows if r["kind"] == "oxide")
    print("kJ for one mole of oxygen atoms: " + ", ".join(f"{f} {x:.1f}" for x, f in ladder))
    for o, s in TRADES.items():
        print(f"{o} + FeS: {g[s] + g['Fe0.947O'] - g[o] - g['FeS']:.1f} kJ")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault("the report is not the file that was read for this data set; compare the tables by eye")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
