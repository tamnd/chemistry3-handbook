"""P3, Chapter 10, fig:mix-parting-with-temperature. The region of two layers: in the model, and measured for aniline and hexane."""

import math

from _p3 import page
from _p3_10 import FIRST, SECOND, pl, tint

from chb.figlib import FULL, figure

H = 2.9
# per cent of aniline by mass in the two layers, from the International Critical Tables, volume III, page 397
HEXANE_SIDE = ((7.2, 20), (10.0, 30), (14.0, 40), (23.1, 50), (29.0, 55), (37.6, 58))
ANILINE_SIDE = ((89.6, 30), (86.8, 40), (80.6, 50), (74.8, 55), (68.0, 58))
TOP = (52.0, 59.6)


def edge(x):
    """T/Tc where a liquid with the mole fraction x begins to part: the slope of G is zero, with omega = 2 R Tc."""
    return 1.0 if abs(x - 0.5) < 1e-6 else 2 * (1 - 2 * x) / math.log((1 - x) / x)


@figure("p3-10-parting-with-temperature", size=(FULL, H), kind="graph",
        alt="Two graphs of temperature against composition. Left, the model: a dome with its top at a mole fraction of one half and "
            "the critical temperature. Right, aniline and hexane: measured dots make a dome from 7 percent aniline at 20 degrees "
            "Celsius up to 59.6 degrees at 52 percent and down to 90 percent at 30 degrees. Two layers under each dome, one liquid "
            "above.")
def parting(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0.4, 1.2), box=(1.1, 1.0, 6.0, 6.1))
    pts = [f(x, edge(x)) for x in [0.0072 + 0.9856 * k / 400 for k in range(401)] if edge(x) >= 0.4]
    c.path([*pts, f(1, 0.4), f(0, 0.4)], color=None, closed=True, fill=tint(FIRST, 0.82))
    f.axes("", r"T/T_{\mathrm{c}}", xticks=(0, 0.5, 1), yticks=(0.4, 0.6, 0.8, 1, 1.2), over=0.15)
    c.path(pts, color=FIRST, width=1.2)
    c.text((3.55, 0.25), "mole fraction of A")
    f2 = pl.Frame(c, (0, 100), (20, 70), box=(7.7, 1.0, 12.6, 6.1))
    line = [f2(*p) for p in (*HEXANE_SIDE, TOP, *ANILINE_SIDE[::-1])]
    c.path([*line, f2(89.6, 20), f2(7.2, 20)], color=None, closed=True, fill=tint(SECOND, 0.82))
    f2.axes("", r"\theta", "", "°C", xticks=(0, 50, 100), yticks=(20, 30, 40, 50, 60, 70), over=0.15)
    c.path(line, color=SECOND, width=0.8)
    c.points(line, r=2.3, color=SECOND)
    c.text((10.15, 0.25), r"\% aniline by mass, rest hexane")
    for g, low, high in ((f, (0.5, 0.65), (0.5, 1.1)), (f2, (50, 35), (50, 65))):
        c.text(g(*low), "two layers")
        c.text(g(*high), "one liquid")
