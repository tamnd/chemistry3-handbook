"""P2, Chapter 2, fig:sol-sea-water-balance. The charges in one kilogram of the reference sea water, plus and minus."""

import csv
import os

from _p2_02 import SOLID, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
with open(os.path.join(ROOT, "data", "P2", "sea-water-reference", "extract", "composition.csv"), encoding="utf-8") as file:
    ROWS = [(r["solute"], int(r["charge"]), int(r["x_1e-7"]) * 1e-7) for r in csv.DictReader(file)]
PER_KG = 35.16504 / 31.4038218 * 1000           # mmol of salt in 1 kg of sea water
CHARGE = {name: abs(z) * x * PER_KG for name, z, x in ROWS if z}
SIDE = {s: [n for n, z, _ in ROWS if z * s > 0] for s in (1, -1)}
SUM = {s: sum(CHARGE[n] for n in SIDE[s]) for s in SIDE}
assert abs(SUM[1] - SUM[-1]) < 1e-6 and round(SUM[1], 1) == 605.6
assert [round(CHARGE[n], 1) for n in ("Na+", "Mg^2+", "Cl-", "SO4^2-")] == [469.0, 105.6, 545.9, 56.5]
COLOURS = {"Na+": el.colour("Na"), "Mg^2+": el.colour("Mg"), "Ca^2+": el.colour("Ca"), "K+": el.colour("K"),
           "Cl-": el.colour("Cl"), "SO4^2-": el.colour("S")}

@figure("p2-02-sea-water-balance", size=(FULL, 1.75), kind="graph",
        alt="Two level bars of equal length, 605.6 millimoles of charge. The upper bar is sodium 469, magnesium 106, calcium "
            "20.6 and potassium 10.2. The lower bar is chloride 546, sulfate 56.5, and a thin end for seven small ions.")
def sea_water_balance(c):
    f = pl.Frame(c, (0, 640), (0, 2.3), box=(0, 0, 12.4, 2.7))
    f.axes("\\text{charge in 1 kg}", "", xunit="mmol", xticks=[0, 100, 200, 300, 400, 500, 600], yticks=[])
    for s, y in ((1, 1.3), (-1, 0.25)):
        at = 0.0
        shown = [n for n in SIDE[s] if n in COLOURS]
        rest = sum(CHARGE[n] for n in SIDE[s] if n not in COLOURS)
        for n, q in [(n, CHARGE[n]) for n in shown] + [("", rest)]:
            p, r = f(at, y), f(at + q, y + 0.7)
            c.path([p, (r[0], p[1]), r, (p[0], r[1])], closed=True, color="ink", width=0.4,
                   fill=tint(COLOURS[n], 0.45) if n else SOLID)
            if q > 40:
                c.label(((p[0] + r[0]) / 2 + (0.05 if q < 60 else 0), (p[1] + r[1]) / 2), ch.tex(n), pos="center")
            at += q
        c.text((-0.2, (f(0, y)[1] + f(0, y + 0.7)[1]) / 2), "plus" if s > 0 else "minus", pos="left", gap=0)
    top = f(0, 2.0)[1]
    for n, shift in (("Ca^2+", -0.22), ("K+", 0.3)):
        mid = sum(CHARGE[m] for m in SIDE[1][:SIDE[1].index(n)]) + CHARGE[n] / 2
        c.label((f(mid, 0)[0] + shift, top + 0.3), ch.tex(n), pos="center")
