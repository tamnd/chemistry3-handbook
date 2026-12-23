"""A1, Chapter 1, fig:qst-lake-answer. Nine bottles in the lake: five in the warm water, three in the cold water, one at the brook."""

from _a1 import ANALYTE, INDICATOR, TITRANT
from _a1_01 import CUT, LAYER, MAP, STRUT, SURFACE, bed, lake, page

from chb.figlib import FULL, figure

KIND = {"warm": (TITRANT, "w"), "cold": (ANALYTE, "c"), "brook": (INDICATOR, "b")}
ABOVE = (("warm", 1.7, 1.5), ("warm", 1.95, 3.6), ("warm", 4.2, 1.75), ("warm", 4.15, 3.45), ("warm", 4.75, 2.35), ("cold", 2.6, 2.2), ("cold", 3.05, 2.0),
         ("cold", 3.5, 2.3), ("brook", 0.72, 2.5))
CUTS = (("brook", 0.72, 3.1), ("warm", 4.75, 2.75), ("cold", 2.6, 1.55), ("cold", 3.05, 1.15), ("cold", 3.5, 0.9))
assert [sum(k == n for k, *_ in ABOVE) for n in ("warm", "cold", "brook")] == [5, 3, 1]
assert all(bed(x) < y < (LAYER if k == "cold" else SURFACE) for k, x, y in CUTS) and all(y > LAYER for k, _, y in CUTS if k != "cold")


@figure("a1-01-answer-plans", size=(FULL, 2.55), aspect="auto", kind="map",
        alt="The same lake with nine bottles. Five lie in the warm water in all parts of the map, three in the cold water of the deep hole at three depths, and one at the "
            "mouth of the brook. The cut shows the bottle at the brook, one in the warm water and the three in the cold.")
def answer(c):
    page(c, FULL, 2.55)
    lake(c, dots=ABOVE)
    for (x0, y0), dots in ((MAP, ABOVE), (CUT, CUTS)):
        for k, x, y in dots:
            colour, letter = KIND[k]
            c.circle((x0 + x, y0 + y), 0.2, n=30, fill="white", color=colour, width=1.6)
            c.text((x0 + x, y0 + y), STRUT + letter, color=colour)
    for x, k, t in ((0.4, "warm", "five in the warm water"), (5.4, "cold", "three in the cold water"), (10.4, "brook", "one at the brook")):
        colour, letter = KIND[k]
        c.circle((x, 6.05), 0.2, n=30, fill="white", color=colour, width=1.6)
        c.text((x, 6.05), STRUT + letter, color=colour)
        c.text((x + 0.3, 6.05), STRUT + t, pos="right")
