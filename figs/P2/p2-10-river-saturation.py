"""P2, Chapter 10, fig:sto-river-saturation. The saturation ratio of calcite in two rivers against the pH."""

import csv
import math
import os

from _p2_10 import K1, K2, KH, KSP, MARK, STONE, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MASS = {"Ca^2+": 40078.0, "HCO3-": 61017.0}
CONC, PH = {}, {}
with open(os.path.join(ROOT, "data", "P2", "rivers-hem-1985", "extract", "rivers.csv"), encoding="utf-8") as file:
    for r in csv.DictReader(file):
        if r["constituent"] in MASS:
            CONC.setdefault(r["river"], {})[r["constituent"]] = float(r["mg_per_L"]) / MASS[r["constituent"]]
with open(os.path.join(ROOT, "data", "P2", "rivers-hem-1985", "extract", "other.csv"), encoding="utf-8") as file:
    for r in csv.DictReader(file):
        PH[r["river"]] = float(r["pH"])


def ratio(river, ph):
    w = CONC[river]
    return w["Ca^2+"] * K2 * w["HCO3-"] / 10 ** -ph / KSP


def in_air(river):
    """The pH when the water has only as much carbon dioxide as outside air gives it, with the same hydrogencarbonate."""
    return -math.log10(K1 * KH * 4.2e-4 / CONC[river]["HCO3-"])


assert round(ratio("mississippi", PH["mississippi"]), 2) == 0.62 and round(ratio("amazon", PH["amazon"]), 4) == 0.0015
assert round(in_air("mississippi"), 1) == 8.5 and round(in_air("amazon"), 1) == 7.7
assert round(ratio("mississippi", in_air("mississippi")), 1) == 7.2 and round(ratio("amazon", in_air("amazon")), 3) == 0.023


@figure("p2-10-river-saturation", size=(FULL, 3.0), kind="graph",
        alt="The saturation ratio of calcite on a log axis from 0.0001 to 100 against the pH from 6 to 9. Two rising straight "
            "lines, the Mississippi about 400 times higher than the Amazon. On each line an open dot at the measured pH and "
            "an arrow up to a full dot, the place in outside air. Mississippi 0.62 to 7.2, across the line of 1. Amazon "
            "0.0015 to 0.023, far below it.")
def river_saturation(c):
    f = pl.Frame(c, (6, 9), (-4, 2), box=(0, 0, 20.5, 7.6))
    c.path([f(6, 0), f(9, 0), f(9, 2), f(6, 2)], closed=True, color=None, fill=tint(STONE, 0.35), layer=BACK)
    f.axes("\\text{pH}", "\\Omega", xticks=[6, 7, 8, 9], yticks=[-4, -3, -2, -1, 0, 1, 2],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1", "10", "100"])
    c.segment(f(6, 0), f(9, 0), color="ink", width=1.2)
    c.text(f(6.05, 0.5), "calcite can form", pos="right", gap=0)
    c.text(f(6.05, -0.35), "calcite dissolves", pos="right", gap=0)
    for river, name, at in (("mississippi", "Mississippi", (6.4, -1.6)), ("amazon", "Amazon", (8.35, -1.55))):
        top = min(9.0, 6 + (2 - math.log10(ratio(river, 6.0))))
        c.path([f(6, math.log10(ratio(river, 6.0))), f(top, math.log10(ratio(river, top)))], color="muted", width=1.0)
        p, q = PH[river], in_air(river)
        a, b = f(p, math.log10(ratio(river, p))), f(q, math.log10(ratio(river, q)))
        c.arrow(a, b, color=MARK, width=2.2)
        c.circle(a, 0.2, color="ink", width=1.0, fill="white")
        c.circle(b, 0.2, color=None, fill=MARK)
        c.text(f(*at), name, pos="right", gap=0)
    c.text(f(7.45, -0.45), "as measured", pos="right", gap=0)
    c.text(f(8.42, 0.38), "in outside air", pos="right", gap=0)
