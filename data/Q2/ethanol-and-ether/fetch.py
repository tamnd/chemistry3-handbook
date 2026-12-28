#!/usr/bin/env python3
"""Total energies of ethanol and dimethyl ether by two methods in seven sets, and their waves at one level, copied from CCCBDB. For Chapter 1 of volume Q2.

usage:
  python fetch.py --check        check the tables, and compute the heat again. Only the standard library, no network
  python fetch.py --cut FOLDER   take the numbers from pages of CCCBDB that were saved before: energy-ether.html, energy-straight.html and
                                 energy-bent.html, and the lists of waves waves-ether.html and waves-straight.html
"""

import csv
import math
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                     # kJ/mol for one hartree
WAVE = 0.011962659                 # kJ/mol for one wave per centimetre
R, T = 0.0083144626, 298.15
SETS = ["STO-3G", "3-21G", "6-31G*", "6-31G**", "cc-pVDZ", "cc-pVTZ", "cc-pVQZ"]
SHAPES = [("HF", "6-31G*"), ("MP2", "cc-pVTZ"), ("B2PLYP", "aug-cc-pVTZ")]       # all levels that the page of the bent shape has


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


def read(path, mark):
    """The values of one page: {(method, set): value}. `mark` is a set that stands in the head of the table that we want."""
    p, out = Page(), {}
    with open(path, encoding="utf-8", errors="replace") as f:
        p.feed(f.read())
    for t in p.tables:
        head = None
        for r in t:
            r = [re.sub(r"\s+", " ", w).strip() for w in r]
            if len(r) > 3 and r[:2] == ["", ""]:
                head = r[2:] if mark in r else None
                continue
            if head and len(r) == len(head) + 2:
                r = r[1:]
            if head and len(r) == len(head) + 1:
                out.update({(r[0], h): v for h, v in zip(head, r[1:]) if v and (r[0], h) not in out})
    return out


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def cut(folder):
    def at(n):
        return os.path.join(folder, n + ".html")

    e = {n: read(at("energy-" + n), "STO-3G") for n in ("straight", "ether")}
    write("energies", ["method", "set", "structure", "energy_Eh"], [[m, s, n, e[n][m, s]] for m in ("HF", "B3LYP") for s in SETS for n in ("straight", "ether")])
    bent = read(at("energy-bent"), "aug-cc-pVTZ")
    write("shapes", ["method", "set", "straight_Eh", "bent_Eh"], [[*k, e["straight"][k], bent[k]] for k in SHAPES])
    rows = []
    for n in ("straight", "ether"):
        p = Page()
        with open(at("waves-" + n), encoding="utf-8", errors="replace") as f:
            p.feed(f.read())
        w = [int(r[2]) for t in p.tables for r in t if len(r) == 10 and re.fullmatch(r"\s*\d+\s*", r[0])]
        rows += [[n, v] for v in sorted(w)]
    write("waves", ["structure", "wave_per_cm"], rows)


def heat():
    """The three parts of the heat for each molecule in kJ/mol: the energy at rest, half a quantum for each wave, and the warming from 0 K to 25 degrees."""
    out = {}
    for n in ("straight", "ether"):
        e = next(float(r["energy_Eh"]) for r in table("energies") if (r["method"], r["set"], r["structure"]) == ("B3LYP", "cc-pVTZ", n))
        w = [WAVE * float(r["wave_per_cm"]) for r in table("waves") if r["structure"] == n]
        out[n] = (e * KJ, sum(w) / 2, 4 * R * T + sum(x / math.expm1(x / (R * T)) for x in w))
    return out


def check():
    e = {(r["method"], r["set"], r["structure"]): float(r["energy_Eh"]) for r in table("energies")}
    assert len(e) == 28
    gap = {m: [round(KJ * (e[m, s, "ether"] - e[m, s, "straight"]), 1) for s in SETS] for m in ("HF", "B3LYP")}
    assert gap == {"HF": [-3.2, 24.9, 28.9, 42.1, 42.9, 43.1, 44.0], "B3LYP": [-16.4, 15.7, 23.0, 34.8, 36.3, 42.3, 44.5]}, gap
    w = {n: [int(r["wave_per_cm"]) for r in table("waves") if r["structure"] == n] for n in ("straight", "ether")}
    assert all(len(v) == 3 * 9 - 6 and min(v) > 0 for v in w.values())            # no wave is missing, and both are minima
    # the sums that the pages print, 17477 and 17408 per centimetre
    assert abs(sum(w["straight"]) / 2 - 17477) <= 1 and abs(sum(w["ether"]) / 2 - 17408) <= 1
    h = heat()
    parts = [b - a for a, b in zip(h["straight"], h["ether"])]
    print("gap:", gap)
    print("bent minus straight:", [(r["method"], r["set"], round(KJ * (float(r["bent_Eh"]) - float(r["straight_Eh"])), 2)) for r in table("shapes")])
    print("heat:", {n: [round(x, 1) for x in v[1:]] for n, v in h.items()}, [round(x, 2) for x in parts], round(sum(parts), 1))
    print("ethanol-and-ether: 2 methods, 7 sets, 42 waves, all right")


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    check()
