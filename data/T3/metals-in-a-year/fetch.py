#!/usr/bin/env python3
"""Six metals: how many tonnes the world made in 2024 and, by an estimate, in 2025.

usage:
  python3 -I fetch.py --check       check the numbers of the chapter, without the network
  python3 -I fetch.py DIR           get the five sheets of the US Geological Survey into DIR, read their totals with pdftotext, compare, then check

Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-%s.pdf"
# the numbers of the row "World total (rounded)" that belong to 2024 and 2025, by their place in the row, and how many tonnes one unit is
ROW = {"palladium": (0, 1, 0.001), "platinum": (2, 3, 0.001), "cobalt": (0, 1, 1), "nickel": (0, 1, 1), "copper": (0, 1, 1000), "iron": (0, 1, 1000000)}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "production.csv"), encoding="utf-8", newline="") as f:
        return {r["metal"]: r for r in csv.DictReader(f)}


def check():
    r = rows()
    if list(r) != list(ROW):
        fault("the six metals are not those of the chapter")
    # tonnes of a product with 100 g/mol that a year of the metal serves at 0.1 percent by moles, as the chapter prints them, and the
    # turns that 1,000,000 t of it need with one percent of a year
    want = {"palladium": (1.8e5, 5.6e5), "platinum": (8.7e4, 1.1e6), "cobalt": (5.3e8, 190), "nickel": (6.6e9, 15), "copper": (3.6e10, 2.8), "iron": (2.3e12, 0.043)}
    for metal, pair in want.items():
        mol = float(r[metal]["t_2025_estimate"]) * 1e6 / float(r[metal]["molar_mass_g_per_mol"])
        got = (mol / 0.001 * 100 / 1e6, 1e12 / 100 / (0.01 * mol))
        print(f"{metal}: {got[0]:.3g} t of product, {got[1]:.3g} turns")
        if any(f"{a:.1e}" != f"{b:.1e}" for a, b in zip(got, pair)):
            fault(f"{metal}: the chapter has {pair}")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        digest = {name: d for d, name in (line.split() for line in f if line.strip())}
    for metal, r in rows().items():
        name = f"mcs2026-{r['sheet']}.pdf"
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            ask = urllib.request.Request(SHEET % r["sheet"], headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(ask, timeout=120) as a, open(path, "wb") as f:
                f.write(a.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != digest.get(name):
                print(f"note: {name} is not the file of the first download")
        text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
        line = [x for x in text.splitlines() if "World total (rounded)" in x][-1]
        n = [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", line)]
        i, k, unit = ROW[metal]
        got = (n[i] * unit, n[k] * unit)
        have = (float(r["t_2024"]), float(r["t_2025_estimate"]))
        if any(abs(a - b) > 1e-6 * b for a, b in zip(got, have)):
            fault(f"{metal}: the sheet gives {got} and the extract has {have}")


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
