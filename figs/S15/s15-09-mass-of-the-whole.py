"""S15, Chapter 9, fig:mlr-mass-of-the-whole. 5 g of sugar in 95 g and in 100 g of water, on two scales."""

from _s15 import MARK, page, pocket_scale
from _s15_09 import tumbler, words

from chb.figlib import FULL, figure


@figure("s15-09-mass-of-the-whole", size=(FULL, 2.6), kind="drawing",
        alt="Two cups on scales. Left: 5 g of sugar and 95 g of water, the scale shows 100 g, and the share is 5 over 100, 5.0 percent. "
            "Right: 5 g of sugar and 100 g of water, the scale shows 105 g, and the share is 5 over 105, 4.8 percent.")
def f(c):
    page(c, FULL, 2.6)
    for x, water in ((3.4, 95), (9.95, 100)):
        whole = 5 + water
        words(c, x, 6.2, f"5 g of sugar + {water} g of water")
        c.arrow((x, 5.92), (x, 5.35), color=MARK, width=1.0)
        top = pocket_scale(c, x, 1.35, f"{whole} g")
        tumbler(c, x, top, 2.3, 2.9, 0.72 * whole / 105)
        c.label((x, 0.6), rf"w = \frac{{5}}{{{whole}}} = {500 / whole:.1f}\,\%", pos="center")
    c.segment((6.67, 0.4), (6.67, 6.2), color="light", width=0.8)
