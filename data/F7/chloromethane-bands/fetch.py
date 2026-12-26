#!/usr/bin/env python3
"""The six measured vibrations of chloromethane, from the CCCBDB of NIST.

usage:
  python fetch.py --check     check the numbers, without the network: does the list fit the count of Chapter 12?
  python fetch.py FOLDER      get the page into FOLDER, read it with a program, and compare it with extract/ as well
"""

import csv
import os
import sys
import urllib.request
from collections import Counter
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://cccbdb.nist.gov/exp2x.asp?casno=74873&charge=0"
COUNT = {"A1": 3, "E": 3}    # what symmetry counts for five atoms in C3v, from figs/F7/_f7_groups.py
SIZE = {"A1": 1, "E": 2}
ATOMS = 5
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "bands.csv"), newline="", encoding="utf-8") as f:
        return [(r["row"], int(r["wavenumber_cm-1"]), r["motion"]) for r in csv.DictReader(f)]


def check():
    data = rows()
    if Counter(r for r, _, _ in data) != COUNT:
        fault("the rows of the list are not the rows of the count")
    n = sum(SIZE[r] for r, _, _ in data)
    if n != 3 * ATOMS - 6:
        fault(f"{n} vibrations")
    print(f"CH3Cl {len(data)} places, {n} vibrations")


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
    """The rows, the wavenumbers and the names of the motions on the saved page."""
    page = Tables()
    with open(path, encoding="utf-8", errors="replace") as f:
        page.feed(f.read())
    for t in page.tables:
        if t and t[0] and t[0][0] == "Mode Number":
            return [(r[1], int(float(r[2])), next(x.replace(" ", "") for x in r if any(w in x for w in ("stretch", "deform", "rock")))) for r in t[2:]]
    return []


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "ch3cl.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    found = read(path)
    # the page has subscripts, so the spaces of the names are lost on the way
    if sorted(found) != sorted((r, v, name.replace(" ", "")) for r, v, name in rows()):
        fault(f"the page has {sorted(found)}")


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
