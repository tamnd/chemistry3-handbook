"""S15, Chapter 11, fig:bur-curved-surface. The curved surface of water in the tube, read at its lowest point."""

from _s15 import MARK, page
from _s15_11 import curve, part, words

from chb.figlib import FULL, figure


@figure("s15-11-curved-surface", size=(FULL, 2.4), kind="drawing",
        alt="A part of a tube, drawn large, with a scale on its left side. The surface of the liquid is a curve that is lowest in the middle and climbs up at the glass. An arrow points at the lowest point with the words read here. Another points at the edge with the words not here.")
def f(c):
    page(c, FULL, 2.4)
    x, w = 5.2, 3.0
    at = part(c, x, 0.5, 5.6, w, 20.72, 21.28, 21.0, deep=0.75)
    y = at(21.0)
    assert abs(curve(x, y, w / 2, 0.75)[10][1] - y) < 1e-9
    c.segment((x - w / 2, y), (8.0, y), color=MARK, width=1.0, dash="dashed")
    c.arrow((8.9, y), (x + 0.12, y), color=MARK, width=1.4)
    words(c, 9.0, y + 0.21, ["read here: the lowest", "point of the curve, 21.00 mL"], color=MARK, pos="right", gap=1)
    c.arrow((8.9, y + 1.35), (x + w / 2 + 0.08, y + 0.78), width=1.1)
    words(c, 9.0, y + 1.6, ["not here: the water", "climbs up at the glass"], pos="right", gap=1)
