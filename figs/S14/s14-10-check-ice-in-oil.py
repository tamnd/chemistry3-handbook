"""S14, Chapter 10, fig:ice-check-ice-in-oil. A cube of ice in cold cooking oil, at the start."""

from _s14 import page
from _s14_10 import OIL, RHO_ICE, WOOD, block, glass

from chb.figlib import WIDE, figure, tint

COLOURS = "real"                                   # the yellow of cooking oil
SHARE = 1 - RHO_ICE / 920
assert 0 < SHARE < 0.005


@figure("s14-10-check-ice-in-oil", size=(WIDE, 2.4), kind="drawing",
        alt="A glass of yellow oil on a table. A cube of ice hangs at the top of the oil, nearly all of it below the surface.")
def oil(c):
    page(c, WIDE, 2.4)
    c.polygon([(1.6, 0.7), (9.2, 0.7), (9.2, 0.95), (1.6, 0.95)], fill=tint(WOOD, 0.4), width=0.9)
    glass(c, 5.4, 1.0, 1.75, 4.6, level=3.7, foot=1.55, fill=tint(OIL, 0.6))
    s = 1.4
    block(c, 5.2, 4.7 + s * (SHARE - 0.5), s)
    c.text((8.3, 4.3), "ice", pos="right", gap=0, size="small")
    c.segment((8.2, 4.3), (5.95, 4.1), color="muted", width=0.8)
    c.text((8.3, 2.4), "cold oil", pos="right", gap=0, size="small")
    c.segment((8.2, 2.4), (6.4, 2.4), color="muted", width=0.8)
    c.text((5.4, 0.3), "at the start", size="small")
