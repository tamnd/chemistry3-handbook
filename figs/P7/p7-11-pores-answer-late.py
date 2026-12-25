"""P7, Chapter 11, fig:imp-pores-answer-late. How far three waves get into a pore."""

import cmath

from _p7 import ANION, ELECTRON, METAL, WATER, page, tint
from _p7_11 import STRUT, say

from chb.figlib import FULL, MARK, figure

CASES = ((0.06, "a fast wave"), (0.30, "25 times slower"), (1.5, "625 times slower"))      # depth over the length of the pore; invented


def strength(x, depth):
    """The height of the swing at x (0 at the mouth, 1 at the closed end) over the height at the mouth, for one long pore."""
    k = (1 + 1j) / depth
    return abs(cmath.cosh(k * (1 - x)) / cmath.cosh(k))


assert strength(1, 0.06) < 1e-6 and strength(0.3, 0.3) < 0.4 and strength(1, 1.5) > 0.9


@figure("p7-11-pores-answer-late", size=(FULL, 2.95), kind="drawing",
        alt="Three times the same long pore in carbon, open at the left and closed at the right, with liquid in it. Charges stand on both walls, and their size is the height of the swing. "
            "For a fast wave there are some at the mouth only, for a wave 25 times slower they reach a third of the way, and for one 625 times slower they fill the pore to its end.")
def pores(c):
    page(c, FULL, 2.95)
    for n, (depth, words) in enumerate(CASES):
        y = 6.3 - 2.35 * n
        x0, x1 = 1.7, 12.9
        c.path([(x0, y - 0.95), (x1, y - 0.95), (x1, y + 0.55), (x0, y + 0.55)], closed=True, width=0.6, color=METAL, fill=tint(METAL, 0.45))
        c.path([(0.3, y - 0.95), (x0, y - 0.95), (x0, y - 0.5), (x1 - 0.5, y - 0.5), (x1 - 0.5, y + 0.1), (x0, y + 0.1), (x0, y + 0.55), (0.3, y + 0.55)], closed=True, width=0.4,
               color=WATER, fill=tint(WATER, 0.87))
        for k in range(28):
            x = k / 27
            s = strength(x, depth)
            if s < 0.12:
                continue
            for side, wall in ((1, y + 0.1), (-1, y - 0.5)):
                px = x0 + 0.15 + (x1 - x0 - 0.85) * x
                c.circle((px, wall - side * 0.11), 0.1 * s, color=ANION, fill=ANION, width=0.2, layer=MARK)
                c.circle((px, wall + side * 0.11), 0.1 * s, color=ELECTRON, fill="white", width=0.8, layer=MARK)
        say(c, (0.3, y + 0.85), r"\textbf{" + words + "}", gap=0)
    c.text((1.0, 6.1), STRUT + "liquid", color=WATER)
    say(c, (12.9, 7.15), "carbon", pos="left", color=METAL, gap=0)
