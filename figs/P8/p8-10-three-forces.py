"""P8, Chapter 10, fig:stl-forces. Weight, lift and drag on a large and a small grain."""

import math

from _p8_10 import BACK, MARK, ORANGE, QUARTZ, RED, RHO_W, STRUT, WATER, arrow, grain, length, page, tint, words

from chb.figlib import figure

def bar(c, x, y, h, colour):
    """A block arrow of the true length h from (x, y)."""
    t = h - math.copysign(min(0.3, abs(h) * 0.55), h)
    c.polygon([(x - 0.045, y), (x - 0.045, y + t), (x - 0.14, y + t), (x, y + h), (x + 0.14, y + t), (x + 0.045, y + t), (x + 0.045, y)], fill=colour, color=None, width=0, layer=MARK)


@figure("p8-10-three-forces", size=(5.3, 2.9), kind="drawing",
     alt="A large ball and a small ball of half its width sink in water. On each an arrow for the weight points down, and arrows for the lift and the drag point up. All arrows of the small ball are eight times shorter. Dashed arrows show the speeds, which differ by a factor of four.")
def three_forces(c):
    page(c, 5.3, 2.9)
    c.polygon([(0.4, 0.4), (13.0, 0.4), (13.0, 6.9), (0.4, 6.9)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
    for x, r, k, n in ((3.6, 0.8, 1.0, "large"), (9.4, 0.4, 1 / 8, "half as wide")):
        y = 3.9
        grain(c, x, y, r, light=0.6)
        w = 3.2 * k
        lift = w * RHO_W / QUARTZ
        s = 0.25 if k == 1 else 0.17
        bar(c, x, y, -w, RED)
        bar(c, x - s, y + r, lift, WATER)
        bar(c, x + s, y + r, w - lift, ORANGE)
        c.path([(x + r + 0.5, y), (x + r + 0.5, y - (2.4 if k == 1 else 0.6))], color="ink", width=1.4, dash="dashed", arrow="->")
        c.text((x + r + 0.7, y - (1.2 if k == 1 else 0.3)), STRUT + "speed" + (" 4" if k == 1 else " 1"), pos="right", gap=0)
        words(c, x - r - 0.95, y, n)
    c.text((3.15, 4.95), STRUT + "lift", pos="left", color=WATER, gap=0)
    c.text((4.05, 5.4), STRUT + "drag", pos="right", color=ORANGE, gap=0)
    c.text((3.4, 1.3), STRUT + "weight", pos="left", color=RED, gap=0)
    words(c, 9.4, 2.4, ["an eighth of the weight,", "a quarter of the speed"])
