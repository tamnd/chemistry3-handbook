"""E1, Chapter 8, fig:lau-exr-towns. The dose of an invented powder in two towns, for a problem."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FULL, figure

DIRT = 40
TOWNS = (("town on granite", 15), ("town on chalk", 60))
WEEK = 20000
assert [WEEK * (DIRT + w) / 1e6 for _, w in TOWNS] == [1.1, 2.0] and [WEEK * w / 1e6 for _, w in TOWNS] == [0.3, 1.2]


@figure("e1-08-prob-two-waters", size=(FULL, 1.25), kind="graph",
        alt="Two bars. The town on granite takes 40 g for the dirt and 15 g for the water. The town on chalk takes 40 g for the dirt and 60 g for the water.")
def towns(c):
    page(c, FULL, 1.25)
    x0, k = 3.2, 0.095
    c.text((x0 + k * DIRT / 2, 2.85), STRUT + "for the dirt")
    c.text((x0 + k * (DIRT + 30), 2.85), STRUT + "for the water")
    for i, (name, w) in enumerate(TOWNS):
        y = 2.1 - 1.2 * i
        c.text((x0 - 0.2, y), STRUT + name, pos="left", gap=0)
        for a, b, colour in ((0, DIRT, "#0F6868"), (DIRT, DIRT + w, "#1D4ED8")):
            c.path([(x0 + k * a, y - 0.36), (x0 + k * b, y - 0.36), (x0 + k * b, y + 0.36), (x0 + k * a, y + 0.36)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.7))
            c.text((x0 + k * (a + b) / 2, y), STRUT + f"{b - a} g")
