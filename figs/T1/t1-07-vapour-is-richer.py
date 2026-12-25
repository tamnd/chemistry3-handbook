"""T1, Chapter 7, Section 1. Propane and butane in the liquid and in the vapour above it, at 20 degrees Celsius."""

from _t1 import page, words
from _t1_07 import BUT, PROP, WATER, A, bubble, chain, rect, rows_of, scattered, tint

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.0
assert round(0.5 * A[20] / bubble(0.5), 2) == 0.80


@figure("t1-07-vapour-is-richer", size=(FULL, H), kind="particles",
        alt="A closed box. In the lower part molecules lie close together: 12 chains of three carbon atoms, propane in red, and 12 chains of four, butane in grey. In the upper part ten molecules fly far apart: 8 are propane and 2 are butane.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 0.3, 8.9
    rect(c, x0, 0.35, x1, 7.2, width=1.4)
    rect(c, x0, 0.35, x1, 2.65, colour=None, fill=tint(WATER, 0.88))
    c.segment((x0, 2.65), (x1, 2.65), color=WATER, width=1.0)
    rows_of(c, x0 + 0.1, 0.45, x1 - 0.1, 2.55, "PB" * 12, 8, r=0.13, seed=5)
    scattered(c, x0 + 0.1, 2.9, x1 - 0.1, 7.1, "PPPPPPPPBB", r=0.13, seed=11, apart=0.35)
    chain(c, 9.6, 6.75, "P", 0.13)
    words(c, 10.15, 6.75, "propane", pos="right", colour=PROP)
    chain(c, 9.6, 6.1, "B", 0.13)
    words(c, 10.15, 6.1, "butane", pos="right", colour=BUT)
    words(c, 9.2, 4.75, ["vapour: 8 of 10", "are propane"], pos="right")
    words(c, 9.2, 1.5, ["liquid: 12 of 24", "are propane"], pos="right")
    pt.not_to_scale(c, (10.3, 0.5))
