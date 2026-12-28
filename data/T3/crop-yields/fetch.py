#!/usr/bin/env python3
"""Tonnes from a hectare in one year: sugar cane, sugar beet and maize in seven countries and in the world, 1961 to 2024.

usage:
  python3 -I fetch.py --check       check the numbers of the chapter, without the network
  python3 -I fetch.py DIR           get the three tables from Our World in Data into DIR, compare the extract with them, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Our World in Data renews its tables. Then the second gives a fault, and one has to look which numbers have changed.
Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "yields.csv")
CROPS = {"cane": ("sugar-cane-yields", ("Brazil", "India", "Thailand", "World")),
         "beet": ("sugar-beet-yields", ("France", "Germany", "Poland", "World")),
         "maize": ("maize-yields", ("Brazil", "Nigeria", "United States", "World"))}
ETHENE = {"cane": 0.14 * 4 * 28.054 / 342.297 * 0.85, "beet": 0.18 * 4 * 28.054 / 342.297 * 0.85, "maize": 0.60 * 2 * 28.054 / 162.141 * 0.85}
YEARS = range(1961, 2025)
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(("crop", "place", "year", "t_per_ha"))
    for crop, (name, places) in CROPS.items():
        with open(os.path.join(folder, name + ".csv"), encoding="utf-8-sig", newline="") as f:
            value = {(r[0], int(r[2])): float(r[3]) for r in list(csv.reader(f))[1:]}
        for place in places:
            for year in YEARS:
                if (place, year) in value:
                    w.writerow((crop, place, year, f"{value[place, year]:.2f}"))
    return text.getvalue()


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        y = {(r["crop"], r["place"], int(r["year"])): float(r["t_per_ha"]) for r in csv.DictReader(f)}
    if len(y) != 768:
        fault(f"{len(y)} rows, and 12 places with 64 years are 768")
    # hectares for one tonne of ethene in each year, as the tables of the chapter print them
    want = {("cane", "Brazil"): (0.59, 0.34), ("cane", "India"): (0.56, 0.32), ("cane", "Thailand"): (0.81, 0.46),
            ("beet", "France"): (0.54, 0.25), ("beet", "Germany"): (0.67, 0.24), ("beet", "Poland"): (0.72, 0.30),
            ("maize", "Brazil"): (4.33, 1.04), ("maize", "Nigeria"): (7.00, 2.79), ("maize", "United States"): (1.45, 0.50)}
    for (crop, place), pair in want.items():
        got = [1 / y[crop, place, year] / ETHENE[crop] for year in (1961, 2024)]
        print(f"{crop}, {place}: {got[0]:.2f} and {got[1]:.2f} ha")
        if any(abs(a - b) > 0.0051 for a, b in zip(got, pair)):
            fault(f"{crop}, {place}: the chapter has {pair}")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        digest = {name: d for d, name in (line.split() for line in f if line.strip())}
    for name, _ in CROPS.values():
        path = os.path.join(folder, name + ".csv")
        if not os.path.exists(path):
            ask = urllib.request.Request(f"https://ourworldindata.org/grapher/{name}.csv", headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(ask, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != digest.get(name + ".csv"):
                print(f"note: {name}.csv is not the file of the first download")
    text = table(folder)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text:
            fault("extract/yields.csv is not what the source gives")


def main(args):
    folder = [a for a in args if a not in ("--check", "--write")]
    if len(folder) != (0 if args == ["--check"] else 1):
        print(__doc__)
        return 2
    if folder:
        fetch(folder[0], "--write" in args)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
