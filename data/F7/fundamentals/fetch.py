#!/usr/bin/env python3
"""The vibrations of twelve small molecules: their rows and their measured wavenumbers, from the CCCBDB of NIST.

usage:
  python fetch.py --check     check the numbers, without the network: does each list fit the count of Chapter 8?
  python fetch.py FOLDER      get the twelve pages into FOLDER, read them with a program, and compare them with extract/ as well
"""

import csv
import os
import re
import sys
import time
import urllib.request
from collections import Counter
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://cccbdb.nist.gov/exp2x.asp?casno={}&charge=0"
CAS = {"H2O": 7732185, "NH3": 7664417, "CH4": 74828, "CO2": 124389, "BF3": 7637072, "SF6": 2551624, "H2CO": 50000, "C2H4": 74851,
       "PF5": 7647190, "XeF4": 13709610, "CCl4": 56235, "N2O": 10024972}
ATOMS = {"H2O": 3, "NH3": 4, "CH4": 5, "CO2": 3, "BF3": 4, "SF6": 7, "H2CO": 4, "C2H4": 6, "PF5": 6, "XeF4": 5, "CCl4": 5, "N2O": 3}
# what symmetry counts for each molecule, from figs/F7/_f7_groups.py; the two straight molecules are counted by hand
COUNT = {"H2O": "2A1 B2", "NH3": "2A1 2E", "CH4": "A1 E 2T2", "CO2": "Sg Su Pu", "BF3": "A1' 2E' A2''", "SF6": "A1g Eg T2g 2T1u T2u",
         "H2CO": "3A1 B1 2B2", "C2H4": "3Ag B2g 2B3g Au 2B1u 2B2u B3u", "PF5": "2A1' 3E' 2A2'' E''", "XeF4": "A1g B1g B2g A2u B2u 2Eu",
         "CCl4": "A1 E 2T2", "N2O": "2S P"}
GREEK = {"Σ": "S", "Π": "P", "Δ": "D"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "fundamentals.csv"), newline="", encoding="utf-8") as f:
        return [(r["molecule"], r["row"], int(r["wavenumber_cm-1"])) for r in csv.DictReader(f)]


def size(row):
    """How many vibrations share the place: one for A, B and S, two for E and P, three for T."""
    return {"E": 2, "P": 2, "T": 3}.get(row[0], 1)


def check():
    data = rows()
    for m in CAS:
        mine = [(r, v) for n, r, v in data if n == m]
        want = Counter()
        for word in COUNT[m].split():
            k = re.match(r"\d?", word).group()
            want[word[len(k):]] += int(k or 1)
        if Counter(r for r, _ in mine) != want:
            fault(f"{m}: the rows of the list are not the rows of the count")
        n = sum(size(r) for r, _ in mine)
        if n != 3 * ATOMS[m] - (5 if m in ("CO2", "N2O") else 6):
            fault(f"{m}: {n} vibrations")
        print(f"{m:5} {len(mine):2} places, {n:2} vibrations")


class Tables(HTMLParser):
    """All tables of a page, as lists of rows of words."""

    def __init__(self):
        super().__init__()
        self.tables, self.open = [], []

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
            self.open.append(self.tables[-1])
        elif tag == "tr" and self.open:
            self.open[-1].append([])
        elif tag in ("td", "th") and self.open and self.open[-1]:
            self.open[-1][-1].append("")

    def handle_endtag(self, tag):
        if tag == "table" and self.open:
            self.open.pop()

    def handle_data(self, data):
        if self.open and self.open[-1] and self.open[-1][-1]:
            self.open[-1][-1][-1] += data.strip()


def read(path):
    """The rows and the wavenumbers of one saved page."""
    page = Tables()
    with open(path, encoding="utf-8", errors="replace") as f:
        page.feed(f.read())
    for t in page.tables:
        if t and t[0] and t[0][0] == "Mode Number":
            found = []
            for r in t[2:]:
                name = r[1].replace("′", "'").replace("″", "''").replace('"', "''")
                name = "".join(GREEK.get(x, x) for x in name)
                found.append((name, int(float(r[2]))))
            return found
    return []


def fetch(out):
    os.makedirs(out, exist_ok=True)
    data = rows()
    for m, cas in CAS.items():
        path = os.path.join(out, m.lower() + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(cas), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(6)
        found, mine = read(path), [(r, v) for n, r, v in data if n == m]
        if sorted(found) != sorted(mine):
            fault(f"{m}: the page has {sorted(found)}")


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
