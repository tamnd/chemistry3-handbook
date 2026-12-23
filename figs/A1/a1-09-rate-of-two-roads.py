"""A1, Chapter 9, fig:grv-two-roads. The birth of seeds and the growth of crystals against the supersaturation ratio, as shapes of a simple model."""

import math

from _a1_09 import ANALYTE, STRUT, TITRANT, lines, page, tint

from chb.figlib import FULL, figure

H = 2.65


def growth(s):
    return 0.42 * s


def birth(s):
    """The shape of the classical model, exp(-B/ln^2(1 + s)), scaled for the picture."""
    return 0 if s < 0.05 else 60 * math.exp(-13.0 / math.log(1 + s) ** 2)


CROSS = next(k / 100 for k in range(100, 1000) if birth(k / 100) > growth(k / 100))
assert birth(3) < 0.1 and 4 < CROSS < 9


@figure("a1-09-rate-of-two-roads", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves against the supersaturation ratio, without numbers. Growth rises as a straight line. The birth of seeds stays almost zero for a long time and then shoots up and crosses the line. "
            "Left of the crossing stands: few seeds, large crystals. Right of it: many seeds, small grains.")
def roads(c):
    page(c, FULL, H)
    x0, y0, sx, sy = 0.9, 0.95, 1.2, 0.95
    k = x0 + CROSS * sx
    top = 5.9
    c.polygon([(x0, y0), (k, y0), (k, top), (x0, top)], fill=tint(ANALYTE, 0.93), color=None)
    c.polygon([(k, y0), (12.9, y0), (12.9, top), (k, top)], fill=tint(TITRANT, 0.92), color=None)
    c.arrow((x0, y0), (13.2, y0), color="ink", width=1.2)
    c.arrow((x0, y0), (x0, 6.3), color="ink", width=1.2)
    c.path([(x0 + sx * i / 10, y0 + sy * growth(i / 10)) for i in range(101)], color=ANALYTE, width=2.0)
    pts = [(x0 + sx * i / 50, y0 + sy * birth(i / 50)) for i in range(501)]
    c.path([p for p in pts if p[1] <= top], color=TITRANT, width=2.0)
    c.text((x0 + 0.15, 6.35), STRUT + "how fast", pos="right", color="mutedtext")
    c.text((13.1, 0.45), STRUT + "supersaturation ratio", pos="left", color="mutedtext")
    c.text((x0 + 9.3 * sx, y0 + sy * growth(9.3) - 0.5), STRUT + "growth", color=ANALYTE)
    q = next(p for p in pts if p[1] > 5.2)
    c.text((q[0] - 0.2, 5.4), STRUT + "birth of seeds", pos="left", color=TITRANT)
    lines(c, x0 + 1.9, 4.2, ("few seeds,", "large crystals"))
    lines(c, 11.6, 3.0 + 1.9, ("many seeds,", "small grains"))
