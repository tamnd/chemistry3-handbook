"""S15, Chapter 8, fig:yld-problem-places. A bench after a lab, with four losses to find."""

from _s15 import STRUT, page, spoon
from _s15_08 import dust, funnel, glass, lump

from chb.figlib import FULL, figure


@figure("s15-08-problem-places", size=(FULL, 2.1), kind="drawing",
        alt="A bench. From left to right: an empty glass with white powder on its wall. A spoon with white powder on it. A funnel with a filter paper and powder, over a glass with a cloudy liquid. A lump that is cut open, grey inside and white outside.")
def f(c):
    page(c, FULL, 2.1)
    c.segment((0.2, 0.95), (13.25, 0.95), width=1.2)
    glass(c, 1.5, 0.95, 1.7, 2.2)
    dust(c, 0.72, 1.05, 0.95, 2.9, 26, seed=3, r=0.045)
    dust(c, 2.05, 1.05, 2.28, 2.9, 26, seed=5, r=0.045)
    spoon(c, 4.3, 1.35, 2.4)
    glass(c, 8.0, 0.95, 2.0, 1.75, 0.55, "#6B7280", 0.75)
    dust(c, 7.1, 1.0, 8.9, 1.85, 40, seed=7, r=0.03)
    funnel(c, 8.0, 2.75, 2.5, powder=0.55)
    lump(c, 11.8, 1.72, 0.95)
    for x, t in ((1.5, "the first glass"), (4.8, "the spoon"), (8.0, "the lower glass"), (11.8, "a lump, cut open")):
        c.text((x, 0.5), STRUT + t)
