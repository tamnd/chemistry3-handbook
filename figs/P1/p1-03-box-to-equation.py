"""P1, Chapter 3, fig:lim-box-to-equation. From two boxes to an equation: count, take the change, divide."""

from math import gcd

from _p1_03 import MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"

LEFT, RIGHT = {"CO": 2, "O2": 1}, {"CO2": 2}
BEFORE = {"CO": 5, "O2": 2}
AFTER = ch.react(BEFORE, LEFT, RIGHT)
assert AFTER == {"CO": 1, "CO2": 4}
SPECIES = ("CO", "O2", "CO2")
CHANGE = {s: AFTER.get(s, 0) - BEFORE.get(s, 0) for s in SPECIES}
SMALLEST = gcd(*CHANGE.values())
assert CHANGE == {"CO": -4, "O2": -2, "CO2": 4} and SMALLEST == 2

ALT = ("Two boxes with a table below. Before: five molecules of carbon monoxide and two of oxygen. After: one of carbon "
       "monoxide and four of carbon dioxide. The change is minus 4, minus 2 and plus 4. Divided by 2 it is minus 2, "
       "minus 1 and plus 2.")


@figure("p1-03-box-to-equation", size=(FULL, 3.4), alt=ALT, kind="particles")
def box_to_equation(c):
    for x, contents, word, seed in ((0, BEFORE, "before", 5), (6.6, AFTER, "after", 8)):
        ch.fill(c, ch.box(c, x, 4.0, x + 5.6, 7.6), contents, r=0.34, seed=seed)
        c.text((x + 2.8, 7.95), word)
    c.arrow((5.75, 5.8), (6.45, 5.8), width=1.4)
    cols = (6.0, 8.4, 10.8)
    c.polygon([(0, 0.1), (12.2, 0.1), (12.2, 0.85), (0, 0.85)], color=None, fill=tint(MARK, 0.85))
    for x, s in zip(cols, SPECIES, strict=True):
        c.text((x, 3.42), f"${ch.tex(s)}$")
    c.segment((0, 3.08), (12.2, 3.08), width=0.8)
    rows = (("before", {s: BEFORE.get(s, 0) for s in SPECIES}, False), ("after", {s: AFTER.get(s, 0) for s in SPECIES}, False),
            ("change", CHANGE, True), ("change, divided by 2", {s: v // SMALLEST for s, v in CHANGE.items()}, True))
    for j, (name, values, signed) in enumerate(rows):
        y = 2.7 - 0.74 * j
        c.text((0.15, y), name, pos="right", gap=0)
        for x, s in zip(cols, SPECIES, strict=True):
            v = values[s]
            c.text((x, y), f"$-{-v}$" if v < 0 else f"$+{v}$" if signed else f"${v}$")
