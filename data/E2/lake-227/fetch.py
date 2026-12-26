#!/usr/bin/env python3
"""Nitrogen and phosphorus that were put into Lake 227 each year, 1969 to 2005.

usage: python3 -I fetch.py DIR     get the source into DIR, compare it with SHA256SUMS, then check the typed table
       python3 -I fetch.py --check check the typed table, without the network

Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC2491484/, table 1
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"schindler2008.html": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2491484/"}
TABLE = os.path.join(HERE, "extract", "fertilizer.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def check():
    with open(TABLE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    years = [y for r in rows for y in range(int(r["from"]), int(r["to"]) + 1)]
    if years != list(range(1969, 2006)):
        fault("the periods do not follow each other")
    ratio = {"1969": 12.1, "1970": 12.4, "1975": 4.66, "1983": 5.54, "1984": 4.66, "1990": 0, "1998": 0, "1999": 0}      # printed in the paper
    for r in rows:
        own = float(r["nitrogen_kg_per_year"]) / float(r["phosphorus_kg_per_year"])
        print(f"{r['from']} to {r['to']}: N to P {own:.2f} by mass")
        if abs(own - ratio[r["from"]]) > 0.1:
            fault("the ratio of " + r["from"] + " is not the printed one")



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
