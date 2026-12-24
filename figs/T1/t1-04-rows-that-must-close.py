"""T1, Chapter 4, Section 1. fig:rxb-rows-that-must-close. The table of the ammonia box with ticks."""

from _t1 import page, words
from _t1_04 import atoms, mass, react, tick

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 2.45
IN = {"N2": 100, "H2": 240, "NH3": 0}
OUT = react(IN, (20, {"N2": -1, "H2": -3, "NH3": 2}))
ROWS = [(name, IN[s], OUT[s], False) for s, name in (("N2", "nitrogen, mol"), ("H2", "hydrogen, mol"), ("NH3", "ammonia, mol"))]
ROWS += [("all molecules, mol", sum(IN.values()), sum(OUT.values()), False)]
ROWS += [(f"{e} atoms, mol", atoms(IN)[e], atoms(OUT)[e], True) for e in "NH"]
ROWS += [("mass, kg", f"{mass(IN) / 1000:.3f}", f"{mass(OUT) / 1000:.3f}", True)]
assert [r[1:3] for r in ROWS] == [(100, 80), (240, 180), (0, 40), (340, 300), (200, 200), (480, 480), ("3.285", "3.285")]


@figure("t1-04-rows-that-must-close", size=(FULL, H), kind="graph",
        alt="A table with the columns in and out. Nitrogen 100 and 80, hydrogen 240 and 180, ammonia 0 and 40, all molecules 340 and 300: no tick, need not close. N atoms 200 and 200, H atoms 480 and 480, mass 3.285 and 3.285 kilograms: a tick at each, must close.")
def way(c):
    page(c, FULL, H)
    t = Table(c, [[str(a), str(b)] for _, a, b, _ in ROWS], head=["in", "out"], left=[r[0] for r in ROWS], at=(4.3, 5.9), height=0.68, widths=[1.8, 1.8])
    for k in (4, 5, 6):
        t.tint(row=k, color="#4D7C0F", k=0.85)
    for k, row in enumerate(ROWS):
        if row[3]:
            tick(c, 8.45, t.y(k), 0.18)
    c.brace((9.0, t.y(0) + 0.3), (9.0, t.y(3) - 0.3))
    c.brace((9.0, t.y(4) + 0.3), (9.0, t.y(6) - 0.3))
    words(c, 9.4, (t.y(1) + t.y(2)) / 2, ["molecules:", "need not close"], pos="right")
    words(c, 9.4, t.y(5), ["atoms and mass:", "must close"], pos="right")
