#!/usr/bin/env python3
"""Oxygen of the Delaware River at Philadelphia, medians of July and August, 1965 to 2022, read from a figure.

usage: python3 -I fetch.py DIR     get the source into DIR, compare it with SHA256SUMS, then check the typed table
       python3 -I fetch.py --check check the typed table, without the network

Source: Delaware River Basin Commission, report 2024-6, figure 1-2
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"drbc2024-6.pdf": "https://www.nj.gov/drbc/library/documents/ALDU_RestorationPathway/Report_RestorationPathway_sept2024.pdf"}
TABLE = os.path.join(HERE, "extract", "july-and-august.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def check():
    with open(TABLE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    years = [int(r["year"]) for r in rows]
    values = [float(r["median_oxygen_mg_per_L"]) for r in rows]
    if years != list(range(1965, 2023)):
        fault("a year is missing")
    if min(values) < 0 or max(values) > 8.2:
        fault("a value lies outside the axis of the figure")
    print(f"mean of the medians 1965 to 1974: {sum(values[:10]) / 10:.2f} mg/L, 2013 to 2022: {sum(values[-10:]) / 10:.2f} mg/L")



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
