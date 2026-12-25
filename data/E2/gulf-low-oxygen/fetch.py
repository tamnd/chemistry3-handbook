#!/usr/bin/env python3
"""Area of the sea floor with less than 2 mg/L of oxygen in the northern Gulf, each summer from 1985 to 2025.

usage: python3 -I fetch.py DIR     get the source into DIR, compare it with SHA256SUMS, then check the typed table
       python3 -I fetch.py --check check the typed table, without the network

Source: https://gulfhypoxia.net/research/shelfwide-cruises/
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"chart-1.png": "https://gulfhypoxia.net/wp-content/uploads/2026/07/chart-1-2026-edit.png", "chart-2.png": "https://gulfhypoxia.net/wp-content/uploads/2026/07/chart-2-2026-edit.png"}
TABLE = os.path.join(HERE, "extract", "area.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def check():
    with open(TABLE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    known = [float(r["area_km2"]) for r in rows if r["area_km2"]]
    if [int(r["year"]) for r in rows] != list(range(1985, 2026)) or len(known) != 39:
        fault("41 years with 39 values were expected")
    mean = sum(float(r["area_km2"]) for r in rows if r["area_km2"] and int(r["year"]) < 2025) / 38
    print(f"mean of 1985 to 2024: {mean:.0f} km2")
    if abs(mean - 14133) > 700:                          # the mean that Turner and Rabalais give in their forecast of 2025
        fault("the mean is far from the mean of the authors")



def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
        os.makedirs(args[0], exist_ok=True)
        for name, url in SOURCES.items():
            path = os.path.join(args[0], name)
            if not os.path.exists(path):
                request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
                with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                    f.write(r.read())
            with open(path, "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                    print("note: " + name + " is not the same file that we read, so compare the numbers by eye")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
