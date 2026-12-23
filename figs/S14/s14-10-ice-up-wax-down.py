"""S14, Chapter 10, fig:ice-up-wax-down. Ice floats in water, and solid wax lies below its own melt."""

from _s14 import MARK, page
from _s14_10 import RHO_0, RHO_ICE, WAX, WOOD, block, glass, rounded

from chb.figlib import FULL, figure, tint

COLOURS = "real"                                   # the pale yellow of wax


@figure("s14-10-ice-up-wax-down", size=(FULL, 2.75), kind="drawing",
        alt="Two glasses on a table. In the left one a cube of ice floats in water and looks out a little. In the right one a pale yellow piece of solid wax lies on the "
            "ground, under clear melted wax.")
def two(c):
    page(c, FULL, 2.75)
    c.polygon([(0.6, 0.95), (12.86, 0.95), (12.86, 1.2), (0.6, 1.2)], fill=tint(WOOD, 0.4), width=0.9)
    glass(c, 3.7, 1.25, 1.6, 4.6, level=3.5, foot=1.45)
    s = 1.35
    block(c, 3.55, 4.75 + s * (0.5 - RHO_ICE / RHO_0), s, turn=0)
    glass(c, 9.76, 1.25, 1.6, 4.6, level=3.5, foot=1.45, fill=tint(WAX, 0.8))
    c.path(rounded(1.7, 0.85, 0.16, 9.6, 1.25 + 0.44), closed=True, fill=tint(WAX, 0.3), color="#7A5E1E", width=1.1)
    c.text((3.7, 0.45), "water with ice")
    c.text((9.76, 0.45), "melted wax with solid wax")
    c.text((0.35, 5.1), "solid", pos="right", gap=0, color=MARK, size="small")
    c.segment((1.2, 5.1), (2.8, 4.95), color=MARK, width=0.9)
    c.text((0.35, 2.4), "liquid", pos="right", gap=0, color=MARK, size="small")
    c.segment((1.3, 2.4), (2.6, 2.6), color=MARK, width=0.9)
    c.text((13.1, 3.6), "liquid", pos="left", gap=0, color=MARK, size="small")
    c.segment((12.15, 3.6), (10.6, 3.5), color=MARK, width=0.9)
    c.text((13.1, 2.2), "solid", pos="left", gap=0, color=MARK, size="small")
    c.segment((12.2, 2.2), (10.2, 1.85), color=MARK, width=0.9)
    c.text((3.7, 6.35), "ice on top", size="small")
    c.text((9.76, 6.35), "wax below", size="small")
