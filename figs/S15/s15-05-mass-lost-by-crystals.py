"""S15, Chapter 5, fig:pct-mass-lost-by-crystals. Blue crystals on a scale, and the pale powder that is left when their water has gone."""

from _s15 import WATER, page
from _s15_05 import crystals, powder, scale, words

from chb.figlib import FULL, figure

COLOURS = "real"
assert round(2.50 - 1.60, 2) == 0.90


@figure("s15-05-mass-lost-by-crystals", size=(FULL, 1.75), kind="drawing",
        alt="Left: blue crystals on a scale that shows 2.50 g. An arrow that goes up says: 0.90 g of water into the air. Right: a pale powder on a scale that shows 1.60 g.")
def f(c):
    page(c, FULL, 1.75)
    top = scale(c, 2.4, 0.75, "2.50 g", w=3.6, name="before: blue crystals")
    crystals(c, 2.4, top, w=2.6)
    top = scale(c, 10.9, 0.75, "1.60 g", w=3.6, name="after: pale powder")
    powder(c, 10.9, top, w=2.6, h=0.75, colour="#1D6FB8", k=0.93)
    c.arrow((4.9, 1.6), (8.4, 1.6), width=1.1)
    for x in (6.0, 6.65, 7.3):
        c.path([(x, 1.85), (x + 0.12, 2.1), (x - 0.12, 2.4), (x, 2.7)], color=WATER, width=1.1, arrow="->")
    words(c, 6.65, 3.55, ["0.90 g of water", "into the air"], color=WATER)
