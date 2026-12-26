"""T1, Chapter 4, Section 1, check question. fig:rxb-check-what-closes. Hydrogen burns in air; which rows must close?"""

from _t1 import page, words
from _t1_04 import atoms, mass, react

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 3.2
IN = {"H2": 20.0, "O2": 12.6, "N2": 47.4, "H2O": 0.0}
OUT = react(IN, (10, {"H2": -2, "O2": -1, "H2O": 2}))
assert round(IN["O2"] / (IN["O2"] + IN["N2"]), 2) == 0.21


def number(v):
    return f"{v:g}"


ROWS = [(n, number(round(IN[s], 1)), number(round(OUT[s], 1))) for s, n in (("H2", "hydrogen, mol"), ("O2", "oxygen, mol"), ("N2", "nitrogen, mol"), ("H2O", "water, mol"))]
ROWS += [("all molecules, mol", number(round(sum(IN.values()), 1)), number(round(sum(OUT.values()), 1)))]
ROWS += [(f"{e} atoms, mol", number(round(atoms(IN)[e], 1)), number(round(atoms(OUT)[e], 1))) for e in "HO"]
ROWS += [("mass, g", f"{mass(IN):.0f}", f"{mass(OUT):.0f}")]


@figure("t1-04-check-what-closes", size=(FULL, H), kind="graph",
        alt="A table with the columns in and out, and an empty square beside each row. Hydrogen 20 and 0, oxygen 12.6 and 2.6, nitrogen 47.4 and 47.4, water 0 and 20, all molecules 80 and 70, H atoms 40 and 40, O atoms 25.2 and 25.2, mass 1771 and 1771 grams.")
def way(c):
    page(c, FULL, H)
    t = Table(c, [list(r[1:]) for r in ROWS], head=["in", "out"], left=[r[0] for r in ROWS], at=(4.6, 7.4), height=0.72, widths=[1.9, 1.9])
    for k in range(len(ROWS)):
        y = t.y(k)
        c.path([(9.3, y - 0.2), (9.7, y - 0.2), (9.7, y + 0.2), (9.3, y + 0.2)], closed=True, width=0.9)
    words(c, 9.5, 7.05, ["must it", "close?"], line=0.36)
    words(c, 10.2, 3.5, ["You put", "the ticks."], pos="right", colour="mutedtext")
