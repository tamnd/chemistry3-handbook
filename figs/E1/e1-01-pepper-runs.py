"""E1, Chapter 1, fig:soa-pepper-runs. Pepper on water before and after one touch of soap, and the pull on one grain."""

import math

from _e1 import MINUS, page
from _e1_01 import SKIN, STRUT, WATER, ellipse, rod, tint, union

from chb.figlib import FILL, FULL, figure

LONG = 1.5                                   # cm for a pull of 72
PULL = {False: (72, 72), True: (40, 72)}      # soap side, clean side
PEPPER = "#3F3A33"


def grains(n=60):
    """Grains evenly over a disc, by the golden angle."""
    return [(math.sqrt((k + 0.5) / n), 137.508 * k) for k in range(n)]


@figure("e1-01-pepper-runs", size=(FULL, 2.75), kind="drawing",
        alt="Two plates of water with pepper, seen from above at a slant. Left: the grains lie all over the water. Right: a finger with soap touches the middle, "
            "and the grains are in a ring at the rim. Below, one grain with two arrows. Left: two equal arrows, 72 and 72. Right: a short arrow of 40 to "
            "the soap and a long one of 72 to the clean water.")
def pepper_runs(c):
    page(c, FULL, 2.75)
    for x, soap in ((3.3, False), (10.15, True)):
        c.path(ellipse((x, 4.6), 3.0, 1.35), closed=True, color="ink", width=1.0, fill="#F7F8FA", layer=FILL)
        c.path(ellipse((x, 4.65), 2.6, 1.1), closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.75), layer=FILL)
        for q, a in grains():
            s = 0.86 + 0.1 * q if soap else 0.95 * q
            c.circle((x + 2.6 * s * math.cos(math.radians(a)), 4.65 + 1.1 * s * math.sin(math.radians(a))), 0.045, fill=PEPPER, color=None, n=12)
        if soap:
            c.path(ellipse((x, 4.65), 1.9, 0.78), closed=True, color=None, fill=tint(MINUS, 0.72), layer=FILL)
            union(c, [rod((x, 4.75), 62, 2.2, 0.2)], SKIN)
            c.text((x - 0.25, 4.3), STRUT + "soap", color=MINUS)
        soapy, clean = PULL[soap]
        y = 1.55
        c.path([(x - 2.9, y - 0.3), (x + 2.9, y - 0.3), (x + 2.9, y), (x - 2.9, y)], closed=True, color=None, fill=tint(WATER, 0.75), layer=FILL)
        if soap:
            c.path([(x - 2.9, y - 0.3), (x, y - 0.3), (x, y), (x - 2.9, y)], closed=True, color=None, fill=tint(MINUS, 0.72), layer=FILL)
        c.circle((x, y), 0.17, fill=PEPPER, color=None)
        c.arrow((x - 0.2, y), (x - 0.2 - LONG * soapy / 72, y), width=1.7, color="#BE123C")
        c.arrow((x + 0.2, y), (x + 0.2 + LONG * clean / 72, y), width=1.7, color="#BE123C")
        c.label((x - 0.2 - LONG * soapy / 144, y + 0.3), str(soapy), pos="center")
        c.label((x + 0.2 + LONG * clean / 144, y + 0.3), str(clean), pos="center")
        c.text((x - 1.7, 0.85), STRUT + ("soap" if soap else "clean water"))
        c.text((x + 1.7, 0.85), STRUT + "clean water")
        c.text((x, 0.3), STRUT + ("the grain runs to the right" if soap else "the grain stays"), color="mutedtext")
