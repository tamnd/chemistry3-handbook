"""A1, Chapter 4, fig:spc-shelf. Eight foods on the scale of pH, with the first constant of the acid that each is known for."""

import csv
from pathlib import Path

from _a1_04 import CIT, CITRIC, FILL, PKA, RIM, STRUT, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FIRST = {"ethanoic acid": PKA["ethanoic acid"][0], "citric acid": CITRIC[0], "tartaric acid": PKA["tartaric acid"][0], "phosphoric acid": PKA["phosphoric acid"][0],
         "malic acid": 3.459}
NAMES = ("vinegar", "lemon juice", "grapefruit juice", "orange juice", "apple", "Concord grapes", "sherry", "a cola")
with open(Path(__file__).resolve().parents[2] / "data" / "A1" / "food-ph-2007" / "extract" / "ph.csv", encoding="utf-8") as file:
    ROWS = [(n, float(r["lowest_ph"]), float(r["highest_ph"]), r["acid"]) for n, r in zip(NAMES, csv.DictReader(file), strict=True)]
assert [round(100 * a) for a in shares(CITRIC, 4.19)] == [6, 74, 20, 0] and len(CIT) == 4


@figure("a1-04-shelf-of-acids", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Eight rows on a scale of pH from 1.5 to 5. Bars: " + ", ".join(f"{n} {a:.2f} to {b:.2f}" if a < b else f"{n} {a:.2f}" for n, a, b, _ in ROWS)
            + ". A dark mark in each row is the first constant of the acid: " + ", ".join(f"{k} {v:.2f}" for k, v in FIRST.items())
            + ". Bars are light on the left of the mark and dark on its right.")
def shelf(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (1.5, 5), (0, 8), box=(5.2, 1.0, 13.1, 6.6))
    f.axes("", "", "", "", xticks=(2, 3, 4, 5), yticks=())
    for x in (2, 3, 4):
        c.segment(f(x, 0), f(x, 8), color="light", width=0.7, layer=0)
    for i, (name, a, b, acid) in enumerate(ROWS):
        y, border = 7.5 - i, FIRST[acid]
        c.text((0.1, f(2, y)[1]), STRUT + name, pos="right")
        c.text((5.0, f(2, y)[1]), STRUT + acid, pos="left", color="mutedtext", size="small")
        if a == b:
            c.circle(f(a, y), 0.15, n=24, fill=FILL[0] if a < border else FILL[2], color=RIM, width=0.8)
        for lo, hi, k in ((a, min(b, border), 0), (max(a, border), b, 2)):
            if lo < hi:
                c.polygon([f(lo, y - 0.22), f(hi, y - 0.22), f(hi, y + 0.22), f(lo, y + 0.22)], fill=FILL[k], color=RIM, width=0.8)
        c.segment(f(border, y - 0.4), f(border, y + 0.4), color="#B45309", width=2.4)
    c.text((9.15, 0.2), "pH", color="mutedtext")
    c.text((5.2, 7.0), STRUT + "light: whole molecule, dark: one proton gone, mark: the first constant", pos="center", color="mutedtext", size="small")
