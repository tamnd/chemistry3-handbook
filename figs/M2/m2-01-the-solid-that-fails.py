"""M2, Chapter 1, fig:cub-fails. The density from the cell divided by the measured one: two solids that pass and an invented one that fails."""

from _m2_01 import CELL, FULL, GREY, ONE, THREE, W, WRONG, cells, page, tint, words
from chb.figlib import figure

M = cells("measured")
ROWS = [(n, float(CELL[k]["density"]) / float(M[k]["density"])) for n, k in (("copper", "5000216"), ("rutile", "9004141"))] + [("MO, invented", 6.02 / 5.78)]
assert [f"{100 * (v - 1):+.1f}" for _, v in ROWS] in (["-0.2", "+0.4", "+4.2"], ["-0.2", "+0.4", "+4.1"])


@figure("m2-01-the-solid-that-fails", size=(FULL, 1.55), kind="graph",
        alt="A chart with three rows and the ratio from 0.98 to 1.06 along the bottom. Copper lies at 0.998 and rutile at 1.004, both in the band of one percent. The invented oxide lies at 1.04, outside the band.")
def f(c):
    page(c, FULL, 1.55)
    x0, x1, base, d = 2.9, W - 0.4, 1.25, 0.72
    top = base + d * 3

    def at(v):
        return x0 + (v - 0.98) / 0.08 * (x1 - x0)

    c.polygon([(at(0.99), base), (at(1.01), base), (at(1.01), top), (at(0.99), top)], fill=tint(THREE, 0.85), color="none")
    for k in range(9):
        v = 0.98 + 0.01 * k
        c.segment((at(v), base), (at(v), top), color="muted" if k != 2 else "ink", width=0.3 if k != 2 else 1.1)
        words(c, at(v), base - 0.28, f"{v:.2f}")
    c.segment((x0, base), (x1, base), color="ink", width=0.8)
    words(c, (x0 + x1) / 2, 0.38, "density from the cell, divided by the measured density")
    for i, (name, v) in enumerate(ROWS):
        y, bad = top - d * (i + 0.5), i == 2
        words(c, x0 - 0.25, y, name, pos="left")
        c.segment((at(1), y), (at(v), y), color=WRONG if bad else ONE, width=1.4)
        c.circle((at(v), y), 0.13, fill=WRONG if bad else ONE, color="white", width=0.4)
        words(c, at(v) + 0.28 if v > 1 else at(v) - 0.28, y, "too heavy" if bad else "passes", WRONG if bad else GREY, pos="right" if v > 1 else "left")
