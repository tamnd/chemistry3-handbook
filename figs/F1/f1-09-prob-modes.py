"""F1, Chapter 9, fig:eig-prob-modes. Four drawn starts of carbon dioxide: one push, two modes, and a molecule that moves away."""

from _f1_09 import FIRST, co2
from _f1_09e import PLACES, keeps

from chb.figlib import FULL, figure

COLOURS = "real"
STARTS = ((1, 0, 0), (-1, 0, 1), (-0.375, 1, -0.375), (1, 1, 1))
assert [any(keeps(PLACES, (k, s)) for k in (0, 1 / 16, 1 / 16 + 1 / 6)) for s in STARTS] == [False, True, True, True]


@figure("f1-09-prob-modes", size=(FULL, 2.2), panels=4, cols=2, kind="drawing",
        alt="Four molecules O C O with springs. (a) An arrow to the right at the left oxygen only. (b) Arrows outwards at both oxygens. "
            "(c) A long arrow to the right at the carbon and short ones to the left at the oxygens. (d) Three equal arrows to the right.")
def prob_modes(*cs):
    for c, s in zip(cs, STARTS, strict=True):
        c.fixed = 1.0
        co2(c, 0, 0, (0, 0, 0), gap=1.6, scale=1.0)
        for x, v in zip((-1.6, 0, 1.6), s, strict=True):
            if v:
                c.arrow((x - 0.4 * v, 0.55), (x + 0.4 * v, 0.55), color=FIRST, width=1.7)
        c.view(-2.4, 2.4, -0.45, 0.85)
