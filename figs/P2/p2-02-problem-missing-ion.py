"""P2, Chapter 2, fig:sol-exr-missing-ion. For a problem: the charge in the mean river water of 1963, without one ion."""

import csv
import math
import os

from _p2_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEFT_OUT = "SO4^2-"
IONS = {}
with open(os.path.join(ROOT, "data", "P2", "rivers-hem-1985", "extract", "rivers.csv"), encoding="utf-8") as file:
    for r in csv.DictReader(file):
        q = float(r["meq_per_L"])
        if r["river"] == "world-1963" and not math.isnan(q) and r["constituent"] != LEFT_OUT:
            IONS[r["constituent"]] = (int(r["charge"]), q)
COLOURS = {"Ca^2+": el.colour("Ca"), "Mg^2+": el.colour("Mg"), "Na+": el.colour("Na"), "K+": el.colour("K"),
           "HCO3-": "#9AA3AE", "Cl-": el.colour("Cl"), "NO3-": MARK}
SUM = [sum(q for z, q in IONS.values() if z * s > 0) for s in (1, -1)]
assert [round(v, 3) for v in SUM] == [1.419, 1.188]


@figure("p2-02-problem-missing-ion", size=(FULL, 1.75), kind="graph",
        alt="Two bars of charge in one litre. Plus: calcium 0.75, magnesium 0.34, sodium 0.27 and potassium 0.06, together "
            "1.42 mmol. Minus: hydrogen carbonate 0.95, chloride 0.22 and nitrate 0.02, together 1.19 mmol.")
def missing_ion(c):
    f = pl.Frame(c, (0, 1.6), (0, 2.6), box=(0, 0, 19.0, 3.9))
    f.axes("\\text{charge in a litre}", "", xunit="mmol", xticks=[0, 0.5, 1, 1.5], yticks=[],
           xticklabels=["0", "0.5", "1.0", "1.5"])
    for y, s, words in ((1.4, 1, "plus"), (0.15, -1, "minus")):
        at = 0.0
        for name, colour in COLOURS.items():
            z, q = IONS[name]
            if z * s <= 0:
                continue
            p, r = f(at, y), f(at + q, y + 1.0)
            c.path([p, (r[0], p[1]), r, (p[0], r[1])], closed=True, color="ink", width=0.4, fill=tint(colour, 0.45))
            if r[0] - p[0] > 1.5:
                c.label(((p[0] + r[0]) / 2, (p[1] + r[1]) / 2), ch.tex(name), pos="center")
            at += q
        c.text((-0.3, f(0, y + 0.5)[1]), words, pos="left", gap=0)
