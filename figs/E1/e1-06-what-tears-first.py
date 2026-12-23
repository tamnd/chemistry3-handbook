"""E1, Chapter 6, fig:pan-tears. A firm waffle comes off whole, a soft one tears. The bars are 2 and 14 of 30 waffles."""

import math

from _e1 import page
from _e1_06 import FILL, STEEL, quad, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BROWN = "#B7791F"


def waffle(c, x, y, w, h=0.62, bites=3, low=None):
    """A waffle in section with round valleys on its upper side; low gives its lower edge from the right to the left."""
    n = 48
    top = [(x + w * k / n, y + h - 0.16 * abs(math.sin(math.pi * bites * k / n)) ** 0.6 + 0.16) for k in range(n + 1)]
    c.path([*top, *(low or [(x + w, y), (x, y)])], closed=True, color=BROWN, width=0.9, fill=tint(BROWN, 0.6), layer=FILL)


@figure("e1-06-what-tears-first", size=(FULL, 2.1), kind="drawing",
        alt="Left a firm waffle hangs whole above a hot plate, with an arrow up. Middle a soft waffle hangs above the plate with a torn lower side, and "
            "pieces of it stay on the plate. Right two bars: 7 percent of the waffles with potato starch stuck and 47 percent of those with rice flour.")
def tears(c):
    page(c, FULL, 2.1)
    y = 1.5
    for x, words in ((0.2, "firm: it lets go"), (4.5, "soft: it tears")):
        quad(c, x, y - 0.35, x + 3.7, y, color=None, fill=tint(STEEL, 0.4), layer=FILL)
        c.arrow((x + 1.85, y + 2.1), (x + 1.85, y + 3.0), color="ink", width=1.6)
        c.text((x + 1.85, 0.7), words, pos="center")
    waffle(c, 0.6, y + 0.95, 2.9)
    x = 4.9
    torn = [(2.9, 0.1), (2.6, 0.0), (2.35, 0.32), (2.0, 0.42), (1.7, 0.18), (1.45, 0.05), (1.2, 0.28), (0.85, 0.36), (0.6, 0.06), (0.3, 0.0), (0, 0.12)]
    waffle(c, x, y + 0.95, 2.9, low=[(x + u, y + 0.95 + v) for u, v in torn])
    for piece in ([(2.6, 0), (2.35, 0.32), (2.0, 0.42), (1.7, 0.18), (1.6, 0)], [(1.35, 0), (1.2, 0.28), (0.85, 0.36), (0.6, 0.06), (0.55, 0)]):
        c.path([(x + u, y + v) for u, v in piece], closed=True, color=BROWN, width=0.9, fill=tint(BROWN, 0.6), layer=FILL)
    f = ph.Frame(c, (0, 2), (0, 50), box=(9.7, 1.5, 13.1, 4.4))
    f.axes("", "", "", "", xticks=[], yticks=[0, 10, 20, 30, 40, 50], over=(0.1, 0.2))
    for k, (one, two, stuck, pattern) in enumerate((("potato", "starch", 2, 0.75), ("rice", "flour", 14, 0.35))):
        v = 100 * stuck / 30
        a, b = f(0.5 + k - 0.28, 0), f(0.5 + k + 0.28, v)
        quad(c, a[0], a[1], b[0], b[1], color=BROWN, width=0.9, fill=tint(BROWN, pattern), layer=FILL)
        c.text(((a[0] + b[0]) / 2, b[1] + 0.22), str(round(v)), pos="center")
        c.text(((a[0] + b[0]) / 2, 1.1), one, pos="center")
        c.text(((a[0] + b[0]) / 2, 0.7), two, pos="center")
    c.text((9.2, 4.95), "stuck, percent of 30 waffles", pos="right", gap=0)
