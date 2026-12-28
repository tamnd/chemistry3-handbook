#!/usr/bin/env python3
"""Total energies of small molecules by many methods and sets, copied one by one from CCCBDB, and what follows from them. For Chapters 2 and 3 of volume Q2.

usage:
  python fetch.py --check        check the tables, and compute the errors again. Only the standard library, no network
  python fetch.py --cut FOLDER   take the numbers from pages of CCCBDB that were saved before; the names of the files stand in PAGES
"""

import csv
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
REACTIONS = {
    "ammonia": "N2 + 3 H2 -> 2 NH3", "shift": "CO + H2O -> CO2 + H2", "methane": "CO + 3 H2 -> CH4 + H2O", "methanol": "CO + 2 H2 -> CH3OH",
    "ethane": "C2H4 + H2 -> C2H6", "ethene": "C2H2 + H2 -> C2H4", "ethanol": "C2H4 + H2O -> C2H5OH", "ring-open": "C2H4O -> CH3CHO",
    "burning": "CH4 + 2 O2 -> CO2 + 2 H2O", "formaldehyde": "CH2O + H2 -> CH3OH", "split": "C2H6 + H2 -> 2 CH4", "ring-to-ethanol": "C2H4O + H2 -> C2H5OH",
    "ethanal": "CH3CHO + H2 -> C2H5OH", "allene": "CH2CCH2 -> CH3CCH", "water": "2 H2 + O2 -> 2 H2O",
}
# The formula in a reaction, the name of the molecule in the set W4-11, and its atoms
NAMES = {"N2": "n2", "H2": "h2", "NH3": "nh3", "CO": "co", "H2O": "h2o", "CO2": "co2", "CH4": "ch4", "CH3OH": "methanol", "C2H4": "c2h4", "C2H6": "c2h6",
         "C2H2": "c2h2", "C2H5OH": "ethanol", "C2H4O": "oxirane", "CH3CHO": "acetaldehyde", "O2": "o2", "CH2O": "h2co",
         "CH2CCH2": "allene", "CH3CCH": "propyne"}
LEVELS = [("HF", "STO-3G"), ("HF", "cc-pVTZ"), ("PBE", "cc-pVTZ"), ("B3LYP", "6-31G*"), ("B3LYP", "cc-pVTZ"),
          ("wB97X-D", "cc-pVTZ"), ("MP2", "cc-pVTZ"), ("CCSD(T)", "cc-pVDZ"), ("CCSD(T)", "cc-pVTZ")]
MAP = [(m, s) for m in ("HF", "LDA", "PBE", "B3LYP", "PBE0", "MP2", "CCSD(T)")
       for s in ("STO-3G", "6-31G*", "cc-pVDZ", "aug-cc-pVDZ", "cc-pVTZ", "aug-cc-pVTZ", "aug-cc-pVQZ")]
RUNGS = ["cc-pVDZ", "cc-pVTZ", "cc-pVQZ", "aug-cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ"]
NEON = [(m, "aug-cc-pVTZ") for m in ("HF", "LDA", "PBE", "B3LYP", "wB97X-D", "B97-D3", "MP2", "CCSD(T)")]
SITE = {"LDA": "LSDA", "PBE": "PBEPBE", "PBE0": "PBE1PBE", "B97-D3": "B97D3"}         # the name of a method on the pages
OTHER = "CCSD(T)//B3LYP/6-31G*"                    # ethanol has CCSD(T) only at this structure
PAGES = {n: n + ".html" for n in [*NAMES.values(), "ne", "ne2", "butane-anti", "butane-gauche", "h2o-dipole"]}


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


def read(folder, name, mark="STO-3G"):
    """The values of one page: {(method, set): value}. `mark` is a set that stands in the head of the table that we want."""
    p, out = Page(), {}
    with open(os.path.join(folder, PAGES[name]), encoding="utf-8", errors="replace") as f:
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
                out.update({(r[0].replace("// ", "//"), h): v for h, v in zip(head, r[1:]) if v and (r[0].replace("// ", "//"), h) not in out})
    return out


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def sides(text):
    """The molecules of a reaction with their numbers: minus on the left side, plus on the right side."""
    n = {}
    for sign, side in zip((-1, 1), text.split(" -> ")):
        for part in side.split(" + "):
            m = re.fullmatch(r"(?:(\d) )?(\w+)", part)
            n[NAMES[m[2]]] = n.get(NAMES[m[2]], 0) + sign * int(m[1] or 1)
    return n


def cut(folder):
    page = {n: read(folder, n) for n in PAGES if n != "h2o-dipole"}

    def get(name, m, s):
        return page[name].get((SITE.get(m, m), s))

    rows = []
    for m, s in LEVELS:
        for n in sorted(NAMES.values()):
            v, at = get(n, m, s), "own"
            if n == "ethanol" and m == "CCSD(T)":
                v, at = read(folder, n, "cc-pVTZ")[OTHER, s], "B3LYP/6-31G*"
            rows.append([m, s, n, at, v])
    write("energies", ["method", "set", "molecule", "structure", "energy_Eh"], rows)
    dipole = read(folder, "h2o-dipole")
    rows = []
    for m, s in MAP:
        h2 = get("h2", m, s) or page["h2"]["CISD", s]       # for two electrons CISD and CCSD(T) are the same
        rows.append([m, s, get("h2o", m, s), h2, get("o2", m, s), dipole.get((SITE.get(m, m), s), "")])
    write("water-map", ["method", "set", "h2o_Eh", "h2_Eh", "o2_Eh", "dipole_h2o_D"], rows)
    write("water-rungs", ["set", "HF_Eh", "MP2_Eh"], [[s, get("h2o", "HF", s), get("h2o", "MP2", s)] for s in RUNGS])
    write("neon", ["method", "set", "ne2_Eh", "ne_Eh"], [[m, s, get("ne2", m, s), get("ne", m, s)] for m, s in NEON])
    both = [k for k in LEVELS if get("butane-anti", *k) and get("butane-gauche", *k)]
    write("butane", ["method", "set", "anti_Eh", "gauche_Eh"], [[m, s, get("butane-anti", m, s), get("butane-gauche", m, s)] for m, s in both])
    write("errors", ["method", "set", "reaction", "reference_kJ_mol", "error_kJ_mol"], errors())


def errors():
    reference = {r["molecule"]: float(r["to_atoms_kcal_mol"]) * 4.184 for r in table("reference")}
    e = {(r["method"], r["set"], r["molecule"]): float(r["energy_Eh"]) for r in table("energies")}
    rows = []
    for m, s in LEVELS:
        for name, text in REACTIONS.items():
            n = sides(text)
            known = -sum(c * reference[x] for x, c in n.items())
            rows.append([m, s, name, f"{known:.1f}", f"{sum(c * e[m, s, x] for x, c in n.items()) * KJ - known:.1f}"])
    return rows


def check():
    assert len(REACTIONS) == 15 and len(LEVELS) == 9 and len(table("reference")) == len(NAMES) == 18
    assert len(table("energies")) == 9 * 18 and len(table("water-map")) == len(MAP)
    for name, text in REACTIONS.items():          # each kind of atom stands as often on the left side as on the right side
        count = {}
        for sign, side in zip((-1, 1), text.split(" -> ")):
            for k, f in re.findall(r"(?:(\d) )?([A-Z]\w*)", side):
                for a, n in re.findall(r"([CHNO])(\d?)", f):
                    count[a] = count.get(a, 0) + sign * int(k or 1) * int(n or 1)
        assert not any(count.values()), name
    known = {(r["method"], r["set"]): r["h2o_Eh"] for r in table("water-map")}
    assert [r["set"] for r in table("water-rungs")] == RUNGS
    assert all(known.get((m, r["set"]), r[m + "_Eh"]) == r[m + "_Eh"] for r in table("water-rungs") for m in ("HF", "MP2"))
    old = [[r[h] for h in ("method", "set", "reaction", "reference_kJ_mol", "error_kJ_mol")] for r in table("errors")]
    assert old == errors()
    for m, s in LEVELS:
        x = {r[2]: float(r[4]) for r in old if r[:2] == [m, s]}
        worst = max(x, key=lambda k: abs(x[k]))
        print(f"{m:8} {s:8} mean {sum(x.values()) / 15:7.1f}  size {sum(map(abs, x.values())) / 15:6.1f}  worst {x[worst]:7.1f} {worst}")
    print("many-levels: 15 reactions, 9 levels, all right")


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    check()
