"""T2, Chapter 10, fig:abx-acid-in-two-liquids. Thirty molecules of an acid between two liquids of equal volume."""

from _t2 import BACK, GREY, STILL, SUGAR, WATER, page, words
from _t2_10 import dots, left, random, rect

from chb.figlib import FULL, figure


@figure("t2-10-acid-in-two-liquids", size=(FULL, 2.8), kind="particles",
        alt="A vessel with two layers of equal height. The upper layer, a solvent, has 20 dots, and the lower layer, water, has 10.")
def views(c):
    page(c, FULL, 2.8)
    rng = random.Random(14)
    rect(c, 3.4, 1.0, 8.6, 3.6, colour=None, fill=WATER, k=0.72, width=0, layer=BACK)
    rect(c, 3.4, 3.6, 8.6, 6.2, colour=None, fill=STILL, k=0.86, width=0, layer=BACK)
    c.segment((3.4, 3.6), (8.6, 3.6), color=GREY, width=1.2)
    c.path([(3.4, 6.6), (3.4, 1.0), (8.6, 1.0), (8.6, 6.6)], color="ink", width=1.5)
    up = dots(c, rng, (3.55, 3.75, 8.45, 6.1), 20, colour=SUGAR, r=0.09, apart=0.42)
    low = dots(c, rng, (3.55, 1.1, 8.45, 3.45), 10, colour=SUGAR, r=0.09, apart=0.42)
    assert (len(up), len(low)) == (20, 10)
    words(c, 8.95, 4.9, ["solvent: 20"], pos="right", colour=STILL)
    words(c, 8.95, 2.3, ["water: 10"], pos="right", colour=WATER)
    c.arrow((2.7, 2.6), (2.7, 4.6), color=SUGAR, width=1.1, both=True)
    words(c, 2.5, 3.6, ["at rest", "2 to 1"], pos="left", colour=SUGAR)
