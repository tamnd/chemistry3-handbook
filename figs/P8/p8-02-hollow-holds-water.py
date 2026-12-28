import math
import random

from _p8 import EDGE, GRAIN, GREY, REPEL, STRUT, WATER, page, tint
from _p8_curve import arc, kelvin

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"
L = kelvin(25)
assert f"{math.exp(L / 20):.2f}" == "1.05" and f"{math.exp(-L / 20):.2f}" == "0.95"


@figure("p8-02-hollow-holds-water", size=(FULL, 2.8), kind="drawing",
        alt="Three pictures in the same air with a relative pressure of 0.95. A flat pond needs 1.00 and dries, with one arrow up. A "
            "drop with a radius of 20 nanometres needs 1.05 and dries faster, with longer arrows. A hollow face in a narrow hole with "
            "the same radius needs 0.95 and stays, with arrows of equal length in both directions.")
def hollow(c):
    page(c, FULL, 2.8)
    rnd = random.Random(3)
    c.rounded_rect(0.3, 1.55, 13.1, 6.2, 0.05, color=GREY, width=0.8)
    for _ in range(46):
        x, y = rnd.uniform(0.5, 12.9), rnd.uniform(3.9, 6.05)
        if math.hypot(x - 6.7, y - 3.15) > 1.3:
            c.circle((x, y), 0.05, color=None, fill=tint(WATER, 0.3), layer=FILL)
    c.polygon([(0.5, 1.75), (4.1, 1.75), (4.1, 3.2), (0.5, 3.2)], color=None, fill=tint(WATER, 0.6), layer=BACK)
    c.segment((0.5, 3.2), (4.1, 3.2), color=EDGE, width=1.8)
    c.circle((6.7, 3.0), 0.85, color=EDGE, width=1.8, fill=tint(WATER, 0.6), layer=FILL)
    # a hole in a solid, with a half ball of air as the end of the water
    x, w = 11.1, 0.85
    c.polygon([(9.3, 1.75), (12.9, 1.75), (12.9, 3.75), (9.3, 3.75)], color=GREY, width=0.8, fill=tint(GRAIN, 0.55), layer=BACK)
    c.path([(x - w, 1.95), *[(p, q) for p, q in arc(x, 3.65, w, 180, 360)], (x + w, 1.95)], closed=True, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.path([(x - w, 3.76), (x - w, 3.65), *arc(x, 3.65, w, 180, 360), (x + w, 3.65), (x + w, 3.76)], closed=True, color=None, fill="white", layer=FILL + 1)
    c.path(arc(x, 3.65, w, 180, 360), color=EDGE, width=1.8, layer=MARK)
    c.arrow((2.3, 3.3), (2.3, 3.95), color=REPEL, width=2.0, layer=MARK)
    for a in (35, 90, 145):
        c.arrow(arc(6.7, 3.0, 0.95, a, 0)[0], arc(6.7, 3.0, 2.0, a, 0)[0], color=REPEL, width=2.0, layer=MARK)
    c.arrow((x - 0.18, 3.0), (x - 0.18, 3.8), color=REPEL, width=2.0, layer=MARK)
    c.arrow((x + 0.18, 3.8), (x + 0.18, 3.0), color=EDGE, width=2.0, layer=MARK)
    c.text((6.7, 6.65), STRUT + r"air with $x = 0.95$ in all three")
    for x, need, what in ((2.3, "needs 1.00", "dries"), (6.7, "needs 1.05", "dries faster"), (11.1, "needs 0.95", "stays")):
        c.text((x, 1.1), STRUT + need)
        c.text((x, 0.55), STRUT + what, color=REPEL if what != "stays" else EDGE)
