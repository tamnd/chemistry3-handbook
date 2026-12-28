#!/usr/bin/env python3
"""Waves and infrared strengths of small molecules in the set 6-31G*, copied from CCCBDB. For Chapter 10 of volume Q2.

usage:
  python fetch.py --check        check the table. Only the standard library, no network
  python fetch.py --cut FOLDER   take the numbers from pages of CCCBDB that were saved before, each named waves-MOLECULE-METHOD.html,
                                 and geom-MOLECULE-METHOD.html for the shapes
"""

import csv
import math
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
SET = "6-31G*"
ATOMS = {"formaldehyde": 4, "dimethyl-ether": 9, "ethanol-anti": 9, "ethanol-gauche": 9, "hydrogen-chloride": 2, "methanol": 6, "acetone": 10,
         "propene": 9, "ethane": 8, "acetaldehyde": 7, "water": 3}
WANTED = [("HF", m) for m in ("formaldehyde", "hydrogen-chloride", "dimethyl-ether", "ethanol-anti", "ethanol-gauche")] 
WANTED += [("PBE", m) for m in ("formaldehyde", "dimethyl-ether", "ethanol-anti")]
WANTED += [("B3LYP", m) for m in ATOMS if m != "ethanol-gauche"]                  # the source has no list for the gauche shape with B3LYP/6-31G*
SHAPES = [("B3LYP", "dimethyl-ether"), ("B3LYP", "ethanol-anti"), ("HF", "ethanol-gauche")]
PAGE = {"ethanol-anti": "ethanol-a", "ethanol-gauche": "ethanol-b"}
LEVEL = {"HF": "HF/6-31G*", "B3LYP": "B3LYP/6-31G*", "PBE": "PBEPBE/6-31G*"}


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


def read(folder, kind, method, name):
    p = Page()
    with open(os.path.join(folder, f"{kind}-{PAGE.get(name, name)}-{method}.html"), encoding="utf-8", errors="replace") as f:
        p.feed(f.read())
    assert LEVEL[method] in re.sub(r"\s+", " ", p.text), (kind, method, name, "the page has another level")
    return [[re.sub(r"\s+", " ", w).strip() for w in r] for r in p.rows]


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def cut(folder):
    rows = []
    for method, name in WANTED:
        got = [(int(r[2]), float(r[4]), 2 if r[1].startswith("E") else 1) for r in read(folder, "waves", method, name) if len(r) == 10 and r[0].isdigit()]
        rows += [[method, SET, name, i + 1, w, f"{s:.3f}", n] for i, (w, s, n) in enumerate(sorted(got))]
    write("waves", ["method", "set", "structure", "number", "wave_per_cm", "strength_km_per_mol", "motions"], rows)
    rows = []
    for method, name in SHAPES:
        got = [r[:4] for r in read(folder, "geom", method, name)
               if len(r) in (4, 8) and re.fullmatch(r"[A-Z][a-z]?\d+", r[0]) and all(re.fullmatch(r"-?\d*\.\d+", v) for v in r[1:4])]
        rows += [[method, SET, name, i + 1, re.sub(r"\d", "", r[0]), *(f"{100 * float(v):.2f}" for v in r[1:])] for i, r in enumerate(got)]
    write("places", ["method", "set", "structure", "atom", "symbol", "x_pm", "y_pm", "z_pm"], rows)


def turn(p):
    """The angle in degrees by which the bond p2-p3 is turned against p0-p1, seen along p1-p2."""
    def minus(a, b): return [x - y for x, y in zip(a, b)]
    def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    def dot(a, b): return sum(x * y for x, y in zip(a, b))
    u, v, w = minus(p[1], p[0]), minus(p[2], p[1]), minus(p[3], p[2])
    m, n = cross(u, v), cross(v, w)
    return abs(math.degrees(math.acos(max(-1.0, min(1.0, dot(m, n) / math.sqrt(dot(m, m) * dot(n, n)))))))


def check():
    waves, motions = {}, {}
    for r in table("waves"):
        waves.setdefault((r["method"], r["structure"]), []).append((float(r["wave_per_cm"]), float(r["strength_km_per_mol"])))
        motions[r["method"], r["structure"]] = motions.get((r["method"], r["structure"]), 0) + int(r["motions"])
    assert set(waves) == set(WANTED), "a list is missing or too many"
    for k, w in waves.items():
        assert motions[k] == max(1, 3 * ATOMS[k[1]] - 6) and w == sorted(w) and w[0][0] > 0 and all(s >= 0 for _, s in w), (k, "waves")
    # Hartree-Fock makes the waves higher than B3LYP, and PBE makes them lower
    for m in ("formaldehyde", "dimethyl-ether", "ethanol-anti", "hydrogen-chloride"):
        assert sum(w for w, _ in waves["HF", m]) > sum(w for w, _ in waves["B3LYP", m]), m
    assert sum(w for w, _ in waves["PBE", "formaldehyde"]) < sum(w for w, _ in waves["B3LYP", "formaldehyde"])
    # our own run of formaldehyde with B3LYP/6-31G*, in data/Q2/spectra-5
    with open(os.path.join(HERE, "..", "spectra-5", "extract", "waves.csv"), encoding="utf-8", newline="") as f:
        own = [float(r["wave_per_cm"]) for r in csv.DictReader(f) if (r["method"], r["structure"]) == ("B3LYP", "formaldehyde")]
    far = max(abs(a - b) for a, (b, _) in zip(sorted(own), waves["B3LYP", "formaldehyde"]))
    assert len(own) == 6 and far < 3, far
    places = {}
    for r in table("places"):
        places.setdefault((r["method"], r["structure"]), []).append((r["symbol"], [float(r[k]) for k in ("x_pm", "y_pm", "z_pm")]))
    assert set(places) == set(SHAPES)
    for (m, n), a in places.items():
        assert sorted(s for s, _ in a) == ["C"] * 2 + ["H"] * 6 + ["O"], (m, n)
    bend = {}
    for k in ("ethanol-anti", "ethanol-gauche"):
        a = next(v for (_, n), v in places.items() if n == k)
        o = next(p for s, p in a if s == "O")
        near = sorted((math.dist(p, o), s, p) for s, p in a if s != "O")
        h, c = near[0], next(x for x in near if x[1] == "C")
        far_c = next(p for s, p in a if s == "C" and p != c[2])
        assert h[1] == "H"
        bend[k] = round(turn([far_c, c[2], o, h[2]]))
    assert bend["ethanol-anti"] == 180 and 50 < bend["ethanol-gauche"] < 75, bend
    print(len(waves), "lists with", sum(map(len, waves.values())), "waves, no imaginary one; largest distance from our own run", round(far, 1), "per centimetre; angles", bend)


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
        check()
    elif sys.argv[1:] == ["--check"]:
        check()
    else:
        sys.exit(__doc__)
