"""A3, Chapter 10: check which ion passes."""

from _a3_10 import ANALYTE, INK, LEFT_EDGE, RIGHT_EDGE, Graph, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-check-which-ion-passes", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The upper part of the region with three corners and the line of the scan just below its tip. Three points lie on the "
            "line. The one with 214.6 is to the left of the left edge, the one with 195.1 is just inside at the tip, and the one "
            "with 177.4 is to the right of the right edge.")
def check_which_ion_passes(c):
    page(c, FULL, 2.8)
    g = Graph(c, (0.58, 0.84), (0.14, 0.29), (1.5, 1.35, 9.4, 4.8), [0.6, 0.65, 0.7, 0.75, 0.8], [0.15, 0.2, 0.25], "$q$", "$a$")
    left = [(0.58, 0.1625), *[p for p in LEFT_EDGE if p[0] > 0.58]]
    right = [*[p for p in RIGHT_EDGE if 0.706 < p[0] < 0.785], (0.7894, 0.14)]
    c.polygon([g(*p) for p in (*left, *right, (0.58, 0.14))], fill=tint(ANALYTE, 0.85), color=None)
    c.path([g(*p) for p in (*left, *right)], color=ANALYTE, width=1.4)
    c.segment(g(0.58, 0.58 * 0.3353), g(0.84, 0.84 * 0.3353), color=INK, width=1.0, dash="dashed")
    for m, dx, dy, pos in ((214.6, -0.2, 0.3, "left"), (195.0877, -0.15, 0.4, "left"), (177.35, 0.25, -0.25, "right")):
        q = 0.7058 * 195.0877 / m
        x, y = g(q, 0.3353 * q)
        c.circle((x, y), 0.12, fill="white", color=INK, width=1.4, layer=3)
        words(c, x + dx, y + dy, f"{m + 1e-6:.1f}", pos=pos)
    words(c, *g(0.68, 0.17), "stays", ANALYTE)
    lines(c, 11.1, 5.2, ["the line of", "the scan"], pos="right")
