"""M2, Chapter 7, fig:rtb-melting. Melting points of the metals from potassium to zinc, from data/M2/melting-row (robie1995). Scandium has no point there."""

import csv
from pathlib import Path

from _m2_bands import ANTI, BAND, BOND, FULL, STRUT, figure, page, pl, say

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data/M2/melting-row/extract/melting-row.csv").open()))
FIRST = [r for r in ROWS if r["row"] == "4"]
SIDE = {"K": "above", "Ca": "left", "Ti": "left", "V": "above", "Cr": "above", "Mn": "below", "Fe": "above", "Co": "above", "Ni": "above", "Cu": "right", "Zn": "above"}


@figure("m2-07-melting-points-of-a-row", size=(FULL, 3.0), kind="graph",
        alt="A graph of melting points against the number of outer electrons. Potassium at 336 kelvin and calcium at 1115 stand low, titanium, vanadium and chromium near 2000 are "
            "the top, manganese drops to 1517, iron, cobalt and nickel are near 1770, copper is at 1358 and zinc at 693. The place of scandium is empty.")
def melting(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (0, 13), (0, 2500), box=(1.7, 1.2, 12.9, 6.7))
    f.axes(x="", y="", xticks=list(range(1, 13)), yticks=[0, 500, 1000, 1500, 2000, 2500])
    pts = [(int(r["electrons"]), float(r["melting_K"])) if r["melting_K"] else None for r in FIRST]
    have = [p for p in pts if p]
    assert max(have, key=lambda p: p[1])[0] == 5 and len(have) == 11
    for a, b in ((0, 2), (2, 11)):
        c.path([f(*p) for p in have[a:b]], color=BAND, width=0.9)
    c.path([f(*have[1]), f(*have[2])], color=BAND, width=0.9, dash="dashed")
    for r, p in zip(FIRST, pts, strict=True):
        if p:
            ink = ANTI if r["symbol"] == "Mn" else BOND
            c.point(f(*p), color=ink, r=2.6)
            c.text(f(*p), STRUT + r["symbol"], pos=SIDE[r["symbol"]], gap=5, color=ink)
    say(c, f(3, 0)[0], f(0, 330)[1], "Sc: not in", "our table", color="mutedtext")
    say(c, 7.3, 0.3, "outer electrons of each atom")
    say(c, 1.85, 7.15, "melting point in K", pos="right")
