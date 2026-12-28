"""T2, Chapter 12, fig:mbr-least-work-curve. The least work for one mole of mixture against its composition, for pure products and for 95 percent."""

from _t2 import MARK, STILL, WATER, page, says, words
from _t2_01 import graph
from _t2_12 import RT, first, mix

from chb.figlib import FULL, figure


@figure("t2-12-least-work-curve", size=(FULL, 2.8), kind="graph",
        alt="Two arches over the share of the first substance from 0 to 1. The upper arch for pure products has its top of 1.7 kJ "
            "in the middle. The lower arch for products with 95 percent has its top at 1.2 kJ and begins and ends at 5 percent from "
            "the edges.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.4, 1.5, 9.4, 6.0), (0, 1), (0, 2), [0, 0.25, 0.5, 0.75, 1], [0, 0.5, 1, 1.5, 2], "share of the first substance in the mixture", "least work in kJ for one mole of mixture")
    c.path([g(i / 200, RT * mix(i / 200)) for i in range(201)], color=WATER, width=2.0)
    c.path([g(0.05 + 0.9 * i / 200, RT * (mix(0.05 + 0.9 * i / 200) - mix(0.05))) for i in range(201)], color=STILL, width=2.0)
    for y, ink in ((RT * mix(0.5), WATER), (RT * (mix(0.5) - mix(0.05)), STILL)):
        c.circle(g(0.5, y), 0.09, fill=ink, color=ink, layer=MARK)
    words(c, 9.7, g(0, 1.72)[1], ["pure products:", "1.72 kJ at the top"], pos="right", colour=WATER)
    words(c, 9.7, g(0, 1.0)[1], ["products with", "95 percent:", "1.23 kJ at the top"], pos="right", colour=STILL)
    says(c, 13.2, 0.35, "computed")
