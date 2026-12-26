"""T1, Chapter 3, Section 1. The slice of the example as two bars. The dry part ties them."""

from _t1 import FILL, WATER, page, tint, words
from _t1_03 import DRY

from chb.figlib import FULL, figure

H = 2.35
DRYSTUFF, WET = 62.0, 38.0
END = DRYSTUFF / 0.88
LEFT = END - DRYSTUFF
assert (f"{END:.1f}", f"{LEFT:.1f}", f"{WET - LEFT:.1f}") == ("70.5", "8.5", "29.5")


@figure("t1-03-dry-bread-ties", size=(FULL, H), kind="drawing",
        alt="Two bars. Before: 62 g of dry stuff and 38 g of water. After: the same 62 g of dry stuff and 8.5 g of water. Two dashed lines join the ends of the dry parts, which are equally long. A piece of 29.5 g that is missing in the second bar has a thin outline and the words: into the air.")
def way(c):
    page(c, FULL, H)
    k, x0 = 10.9 / 100, 1.85

    def part(x, y, g, colour, text, t=0.6, outline=False):
        c.path([(x, y), (x + k * g, y), (x + k * g, y + 0.95), (x, y + 0.95)], closed=True, color="ink" if not outline else WATER, width=1.0 if not outline else 0.8,
               fill=None if outline else tint(colour, t), layer=FILL, dash="solid" if not outline else "dashed")
        words(c, x + k * g / 2, y + 0.475, text)
        return x + k * g

    for y, name, w in ((4.0, "before", WET), (1.5, "after", LEFT)):
        words(c, x0 - 0.15, y + 0.475, name, pos="left")
        x = part(x0, y, DRYSTUFF, DRY, "dry stuff 62 g")
        x = part(x, y, w, WATER, "water 38 g" if name == "before" else "8.5")
    part(x, 1.5, WET - LEFT, WATER, "29.5 g into the air", outline=True)
    for x in (x0, x0 + k * DRYSTUFF):
        c.segment((x, 2.45), (x, 4.0), dash="dashed", width=1.0)
    words(c, x0 + k * DRYSTUFF / 2, 3.22, "the tie: equally long")
    words(c, x0, 5.45, "100 g of bread", pos="right", colour="mutedtext")
    words(c, x0, 0.95, "70.5 g of bread", pos="right", colour="mutedtext")
