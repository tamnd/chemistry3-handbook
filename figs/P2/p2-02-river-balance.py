"""P2, Chapter 2, fig:sol-river-balance. Plus and minus in two river waters, with the gap of the analysis."""

import csv
import math
import os

from _p2_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RIVER = {}
with open(os.path.join(ROOT, "data", "P2", "rivers-hem-1985", "extract", "rivers.csv"), encoding="utf-8") as file:
    for r in csv.DictReader(file):
        q = float(r["meq_per_L"])
        if not math.isnan(q):
            RIVER.setdefault(r["river"], {})[r["constituent"]] = (int(r["charge"]), q)
COLOURS = {"Ca^2+": el.colour("Ca"), "Mg^2+": el.colour("Mg"), "Na+": el.colour("Na"), "K+": el.colour("K"),
           "HCO3-": "#9AA3AE", "SO4^2-": el.colour("S"), "Cl-": el.colour("Cl"), "F-": MARK, "NO3-": MARK}
SUM = {r: [sum(q for z, q in ions.values() if z * s > 0) for s in (1, -1)] for r, ions in RIVER.items()}
assert [round(v, 3) for v in SUM["mississippi"]] == [3.663, 3.646] and [round(v, 3) for v in SUM["amazon"]] == [0.384, 0.440]
assert "K+" not in RIVER["amazon"] and round(100 * (0.440 - 0.384) / 0.824, 1) == 6.8


@figure("p2-02-river-balance", size=(FULL, 2.95), panels=2, kind="graph",
        alt="Stacked bars of charge in one litre, plus beside minus. Mississippi: 3.66 and 3.65, equal to the eye. Amazon, on "
            "a scale nine times finer: 0.384 and 0.440, and a dashed box on the plus bar shows the gap of 0.056.")
def river_balance(a, b):
    for c, river, title, top, ticks in ((a, "mississippi", "Mississippi, 1965", 4.2, [0, 1, 2, 3, 4]),
                                        (b, "amazon", "Amazon, 1963", 4.2 / 9, [0, 0.1, 0.2, 0.3, 0.4])):
        f = pl.Frame(c, (0, 2.6), (0, top), box=(0, 0, 5.4, 4.7))
        f.axes("", "\\text{charge}", yunit="mmol/L", xticks=[], yticks=ticks, yticklabels=[f"{t:g}" for t in ticks])
        for x, s, words in ((0.2, 1, "plus"), (1.45, -1, "minus")):
            at = 0.0
            for name, colour in COLOURS.items():
                z, q = RIVER[river].get(name, (0, 0))
                if z * s <= 0:
                    continue
                p, r = f(x, at), f(x + 0.95, at + q)
                c.path([p, (r[0], p[1]), r, (p[0], r[1])], closed=True, color="ink", width=0.4, fill=tint(colour, 0.45))
                if r[1] - p[1] > 0.38:
                    c.label(((p[0] + r[0]) / 2, (p[1] + r[1]) / 2), ch.tex(name), pos="center")
                at += q
            if river == "amazon" and s > 0:
                p, r = f(x, at), f(x + 0.95, SUM[river][1])
                c.path([p, (r[0], p[1]), r, (p[0], r[1])], closed=True, color=MARK, width=0.9, dash="dashed")
                c.text(((p[0] + r[0]) / 2, (p[1] + r[1]) / 2), "gap", color=MARK)
            c.text((f(x + 0.475, 0)[0], -0.4), words)
        c.text((2.7, 5.75), title)
