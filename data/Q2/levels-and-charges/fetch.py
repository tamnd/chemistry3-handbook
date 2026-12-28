#!/usr/bin/env python3
"""Charges, dipole moments and levels of small molecules in many sets, copied from CCCBDB. For Chapter 11 of volume Q2.

usage:
  python fetch.py --check        check the tables. Only the standard library, no network
  python fetch.py --cut FOLDER   take the numbers from pages of CCCBDB that were saved before: w-mulliken.html, w-esp.html, lv-dipole-water.html,
                                 j-gap1x.html (all for water), lv-gap-MOLECULE.html and lv-price-MOLECULE.html
"""

import csv
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
SETS = ("STO-3G", "6-31G*", "cc-pVDZ", "cc-pVTZ", "cc-pVQZ", "aug-cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ", "Sadlej_pVTZ")
FIELD = ("6-31G*", "6-31+G**", "6-311G*", "cc-pVTZ")                               # the sets in which the source has the charge from the field with B3LYP
WIDE = "aug-cc-pVTZ"
METHODS = ("HF", "B3LYP")
GAP = {"PBE": "PBEPBE", "B3LYP": "B3LYP", "PBE0": "PBE1PBE", "wB97X-D": "wB97X-D", "HF": "HF"}         # our names for five methods, and those of the source
TEN = ("hydrogen", "nitrogen", "carbon-monoxide", "carbon-dioxide", "water", "ammonia", "methane", "ethyne", "ethene", "formaldehyde")
GAPS = {"water": "j-gap1x", "ethene": "lv-gap-ethene", "formaldehyde": "lv-gap-formaldehyde"}


class Page(HTMLParser):
    """All rows of the tables of a page as lists of words, and the whole text."""

    def __init__(self):
        super().__init__()
        self.rows, self.text, self.cell = [], "", False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        elif tag in ("td", "th") and self.rows:
            self.rows[-1].append("")
            self.cell = True

    def handle_endtag(self, tag):
        if tag in ("td", "th", "tr", "table"):
            self.cell = False

    def handle_data(self, data):
        self.text += data + " "
        if self.cell:
            self.rows[-1][-1] += data


def read(folder, name):
    """The numbers of a page, {(method, set): number}, and its text."""
    p = Page()
    with open(os.path.join(folder, name + ".html"), encoding="utf-8", errors="replace") as f:
        p.feed(f.read())
    out, head = {}, []
    for r in [[re.sub(r"\s+", " ", w).strip() for w in r] for r in p.rows]:
        if len(r) > 3 and r[0] == r[1] == "":
            head = r[2:]
            continue
        m = next((x for x in GAP.values() if x in r[:2]), None)
        if m and head:
            for s, v in zip(head, r[r.index(m) + 1:]):
                if re.fullmatch(r"-?\d+\.\d+", v):
                    assert out.setdefault((m, s), float(v)) == float(v), (name, m, s)
    return out, re.sub(r"\s+", " ", p.text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def cut(folder):
    halves, field, dipole, gap = (read(folder, n)[0] for n in ("w-mulliken", "w-esp", "lv-dipole-water", "j-gap1x"))
    level = read(folder, "lv-price-water")[0]
    write("water", ["method", "set", "charge_by_halves", "dipole_D", "level_eV", "gap_eV"],
          [[m, s, *(f"{v:.3f}" for v in (halves[m, s], dipole[m, s], -level[m, s], gap[m, s]))] for m in METHODS for s in SETS])
    write("field", ["method", "set", "charge_by_halves", "charge_from_field"], [["B3LYP", s, f"{halves['B3LYP', s]:.3f}", f"{field['B3LYP', s]:.3f}"] for s in FIELD])
    rows = []
    for n in TEN:
        got, text = read(folder, "lv-price-" + n)
        price, kind = re.search(r"Ionization Energy \(eV\)\s+Uncertainty\s+([\d.]+)", text), "adiabatic" if "vertical I.E. not available" in text else "vertical"
        assert price, n
        rows.append([n, WIDE, *(f"{-got[m, WIDE]:.3f}" for m in METHODS), price[1], kind])
    write("levels", ["structure", "set", "level_HF_eV", "level_B3LYP_eV", "measured_price_eV", "kind"], rows)
    write("gaps", ["structure", "set", *(f"gap_{m}_eV" for m in GAP)], [[n, WIDE, *(f"{read(folder, p)[0][m, WIDE]:.3f}" for m in GAP.values())] for n, p in GAPS.items()])


def check():
    water = {(r["method"], r["set"]): r for r in table("water")}
    assert set(water) == {(m, s) for m in METHODS for s in SETS}
    levels = {r["structure"]: r for r in table("levels")}
    assert set(levels) == set(TEN) and all(r["kind"] in ("vertical", "adiabatic") for r in levels.values())
    for r in levels.values():                                                      # Hartree-Fock puts the highest filled level lower than B3LYP does
        assert float(r["level_HF_eV"]) < float(r["level_B3LYP_eV"]) < 0 < float(r["measured_price_eV"]), r["structure"]
    assert all(float(levels["water"][f"level_{m}_eV"]) == float(water[m, WIDE]["level_eV"]) for m in METHODS), "two pages differ"
    gaps = {r["structure"]: r for r in table("gaps")}
    assert set(gaps) == set(GAPS) and all(0 < float(r["gap_PBE_eV"]) < float(r["gap_B3LYP_eV"]) < float(r["gap_HF_eV"]) for r in gaps.values())
    assert all(float(gaps["water"][f"gap_{m}_eV"]) == float(water[m, WIDE]["gap_eV"]) for m in METHODS)
    # our own runs with B3LYP in data/Q2/charges-3; there the shape is the same in both sets
    with open(os.path.join(HERE, "..", "charges-3", "extract", "charges.csv"), encoding="utf-8", newline="") as f:
        own = {r["set"]: float(r["Mulliken"]) for r in csv.DictReader(f) if (r["structure"], r["symbol"]) == ("water", "O")}
    far = {s: round(float(water["B3LYP", s]["charge_by_halves"]) - own[s.lower()], 3) for s in ("STO-3G", "6-31G*")}
    assert all(abs(v) < 0.07 for v in far.values()), far
    field = table("field")
    assert [r["set"] for r in field] == list(FIELD)
    print(len(water), "levels of water,", len(levels), "molecules with a measured price,", len(gaps), "gaps; charge of oxygen against our own runs:", far)


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
        check()
    elif sys.argv[1:] == ["--check"]:
        check()
    else:
        sys.exit(__doc__)
