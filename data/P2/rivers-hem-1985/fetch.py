"""Fetch the source of the data set rivers-hem-1985 and check the numbers.

J. D. Hem, "Study and Interpretation of the Chemical Characteristics of Natural Water", third edition, U.S. Geological
Survey Water-Supply Paper 2254 (1985), Table 3, page 9.

usage:
  python3 -I fetch.py DIR       download the first part of the report to DIR and compare its checksum, then check
  python3 -I fetch.py --check   check the numbers only, without the network

The table was typed from the picture of the page (page 20 of the file), and the text layer of the scan was compared with it.
The check does not need a second typing: the table prints each ion in mg/L and in meq/L, and one follows from the other.
Date of the first download: 2026-12-22.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://pubs.usgs.gov/wsp/wsp2254/pdf/wsp2254a.pdf"
PDF = "wsp2254a.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
MASS = {"Ca^2+": 40.078, "Mg^2+": 24.305, "Na+": 22.990, "K+": 39.098, "HCO3-": 61.017, "SO4^2-": 96.06, "Cl-": 35.45,
        "F-": 18.998, "NO3-": 62.005}
# The table has numbers that do not follow from the mg/L beside them. They stay as they are printed.
MISFITS = {("world-1963", "SO4^2-"): "0.239 meq/L is 11.5 mg/L, and the table has 11"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, other = table("rivers"), {r["river"]: r for r in table("other")}
    met = set()
    for name, line in other.items():
        ions = [r for r in rows if r["river"] == name]
        if [r["constituent"] for r in ions] != list(MASS):
            fault(f"{name}: the ions are not those of the table")
        plus = minus = solids = 0.0
        for r in ions:
            mg, meq, z, m = float(r["mg_per_L"]), float(r["meq_per_L"]), int(r["charge"]), MASS[r["constituent"]]
            if math.isnan(mg) != math.isnan(meq):
                fault(f"{name}, {r['constituent']}: one of the two numbers is missing")
            if math.isnan(mg):
                continue
            if abs(mg * abs(z) / m - meq) > 0.0011 + 0.002 * meq:
                met.add((name, r["constituent"]))
                if (name, r["constituent"]) not in MISFITS:
                    fault(f"{name}, {r['constituent']}: {mg} mg/L is {mg * abs(z) / m:.3f} meq/L and not {meq}")
            plus, minus = plus + max(z, 0) / abs(z) * meq, minus + max(-z, 0) / abs(z) * meq
            solids += mg * (30.004 / 61.017 if r["constituent"] == "HCO3-" else 1)     # two HCO3- leave one CO3^2-
        solids += float(line["silica_mg_per_L"])
        printed = float(line["dissolved_solids_mg_per_L"])
        if name.startswith("world") and abs(solids - printed) > 0.003 * printed:      # only these two are computed sums
            fault(f"{name}: the solids add up to {solids:.1f} mg/L, and the table has {printed}")
        print(f"{name}: plus {plus:.3f}, minus {minus:.3f} meq/L, gap {100 * (plus - minus) / (plus + minus):+.1f} percent of the sum;"
              f" solids {solids:.1f} mg/L, printed {printed}")
    for key in MISFITS:
        if key not in met:
            fault(f"{key} is in MISFITS and fits now")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(PDF):
        fault("the PDF file is not the one of 2026-12-22")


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
