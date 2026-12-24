"""T1, Chapter 2, Section 4. One loaf with two bars: water against the whole, water against the dry bread."""

from _t1 import FILL, WATER, page, tint, words
from _t1_02 import DRY, bar, loaf

from chb.figlib import FULL, figure

H = 2.35
WET = 0.38
assert f"{WET / (1 - WET):.3f}" == "0.613"


@figure("t1-02-percent-of-what", size=(FULL, H), kind="drawing",
        alt="Left: a loaf of 1 kilogram. Right, above: a bar for the whole loaf, cut into 0.38 water and 0.62 dry bread, with the words wet basis, 38 of 100. Right, below: a bar for the dry bread alone, and under it a shorter bar for the same water, with the words dry basis, 61 for each 100.")
def way(c):
    page(c, FULL, H)
    loaf(c, 0.4, 2.0, 3.4, 2.1)
    for x, y, s in ((1.1, 2.5, 0.1), (1.7, 3.3, 0.14), (2.4, 2.6, 0.08), (3.0, 3.1, 0.12), (2.3, 3.6, 0.07), (0.9, 3.2, 0.07)):
        c.circle((x, y), s, color=DRY, width=0.7, fill="white")
    words(c, 2.1, 1.5, "a loaf of 1.000 kg")
    x, w = 4.7, 8.4
    words(c, x, 5.55, "wet basis: 38 of 100 parts of the loaf", pos="right")
    bar(c, x, 4.2, w, 0.85, [(WET, WATER, "water 0.380 kg"), (1 - WET, DRY, "dry bread 0.620 kg")])
    words(c, x, 3.2, "dry basis: 61 for each 100 parts of dry bread", pos="right")
    c.path([(x, 1.85), (x + (1 - WET) * w, 1.85), (x + (1 - WET) * w, 2.7), (x, 2.7)], closed=True, width=1.0, fill=tint(DRY, 0.65), layer=FILL)
    words(c, x + (1 - WET) * w / 2, 2.27, "dry bread 0.620 kg")
    c.path([(x, 0.8), (x + WET * w, 0.8), (x + WET * w, 1.65), (x, 1.65)], closed=True, width=1.0, fill=tint(WATER, 0.65), layer=FILL)
    words(c, x + WET * w / 2, 1.22, "water 0.380 kg")
    c.segment((x + (1 - WET) * w, 0.6), (x + (1 - WET) * w, 1.85), width=0.8, dash="dashed")
    words(c, x + (1 - WET) * w + 0.05, 2.27, "= 1", pos="right")
    words(c, x + WET * w + 0.02, 1.22, "0.613", pos="right")
