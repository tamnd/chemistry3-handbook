#!/usr/bin/env python3
"""Total energies of single atoms of H, C, N and O at the nine levels of the folder many-levels, copied one by one from CCCBDB. For Chapter 12 of volume Q2.

usage:
  python fetch.py --check        check the table. Only the standard library, no network
  python fetch.py --cut FOLDER   take the numbers from four pages of CCCBDB that were saved before as H.html, C.html, N.html and O.html
"""

import csv
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "energies.csv")
HEAD = ["method", "set", "atom", "energy_Eh"]
ATOMS = "HCNO"
LEVELS = [("HF", "STO-3G"), ("HF", "cc-pVTZ"), ("PBE", "cc-pVTZ"), ("B3LYP", "6-31G*"), ("B3LYP", "cc-pVTZ"),
          ("wB97X-D", "cc-pVTZ"), ("MP2", "cc-pVTZ"), ("CCSD(T)", "cc-pVDZ"), ("CCSD(T)", "cc-pVTZ")]
SITE = {"PBE": "PBEPBE"}                           # the name of a method on the pages


class Page(HTMLParser):
    """All tables of a page as lists of rows of words."""

    def __init__(self):
        super().__init__()
        self.tables, self.open, self.cell = [], [], False

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.open.append([])
        elif tag == "tr" and self.open:
            self.open[-1].append([])
        elif tag in ("td", "th") and self.open and self.open[-1]:
            self.open[-1][-1].append("")
            self.cell = True

    def handle_endtag(self, tag):
        if tag == "table" and self.open:
            self.tables.append(self.open.pop())
            self.cell = False

    def handle_data(self, data):
        if self.cell and self.open and self.open[-1] and self.open[-1][-1]:
            self.open[-1][-1][-1] += data


def read(path):
    """The values of one page: {(method, set): value}."""
    p, out = Page(), {}
    with open(path, encoding="utf-8", errors="replace") as f:
        p.feed(f.read())
    for t in p.tables:
        head = None
        for r in t:
            r = [re.sub(r"\s+", " ", w).strip() for w in r]
            if len(r) > 3 and r[:2] == ["", ""]:
                head = r[2:] if "STO-3G" in r else None
                continue
            if head and len(r) == len(head) + 2:
                r = r[1:]
            if head and len(r) == len(head) + 1:
                out.update({(r[0], h): v for h, v in zip(head, r[1:]) if v and (r[0], h) not in out})
    return out


def cut(folder):
    page = {a: read(os.path.join(folder, a + ".html")) for a in ATOMS}
    with open(FILE, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEAD)
        for m, s in LEVELS:
            for a in ATOMS:
                one = a == "H" and m in ("MP2", "CCSD(T)")          # one electron: nothing comes on top of HF
                w.writerow([m, s, a, page[a][("HF" if one else SITE.get(m, m), s)]])


def check():
    with open(FILE, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    e = {(r["method"], r["set"], r["atom"]): float(r["energy_Eh"]) for r in rows}
    assert list(rows[0]) == HEAD and len(rows) == len(e) == len(LEVELS) * len(ATOMS)
    assert all((m, s, a) in e for m, s in LEVELS for a in ATOMS)
    known = {"H": -0.5, "C": -37.85, "N": -54.59, "O": -75.07}          # close to the energies of the real atoms
    for (m, s, a), v in e.items():
        assert abs(v / known[a] - 1) < (0.07 if s == "STO-3G" else 0.01), (m, s, a)
    for a in "CNO":                                                      # a larger set and more of the pull between electrons lower the energy
        assert e["HF", "STO-3G", a] > e["HF", "cc-pVTZ", a] > e["MP2", "cc-pVTZ", a] > e["CCSD(T)", "cc-pVTZ", a]
        assert e["CCSD(T)", "cc-pVDZ", a] > e["CCSD(T)", "cc-pVTZ", a]
    assert e["MP2", "cc-pVTZ", "H"] == e["CCSD(T)", "cc-pVTZ", "H"] == e["HF", "cc-pVTZ", "H"] > -0.5
    print("free-atoms: 4 atoms, 9 levels, all right")


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    check()
