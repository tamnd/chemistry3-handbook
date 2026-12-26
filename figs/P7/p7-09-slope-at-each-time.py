"""P7, Chapter 9, fig:way-slope-at-each-time. The power of the time in the measured currents of a palladium foil."""

import math

from _p7 import STRUT, page
from _p7_09 import MARK, TIMES, closed_back, foil, names, nearest, power, powers, square

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THICK = 55e-6


def pairs(series, times):
    pts = [nearest(series, t) for t in times]
    return [(math.sqrt(p[0] * q[0]), power(p, q)) for p, q in zip(pts, pts[1:], strict=False)]


OUT, IN = pairs(foil(55, 2), TIMES[:9]), pairs(foil(55, 1), (0.5, 1.1, 2.1, *TIMES[3:]))
assert [round(v, 2) for _, v in OUT] == [-0.34, -0.44, -0.47, -0.46, -0.48, -0.77, -1.38, -1.80]
assert [round(v, 2) for _, v in IN] == [-0.26, -0.26, -0.27, -0.29, -0.31, -0.33, -0.38, -0.44, -0.47]


def model(t, d=0.01):
    """The power of the time for a foil with a closed back."""
    return -0.5 + math.log(closed_back(t * (1 + d), THICK) / closed_back(t / (1 + d), THICK)) / (2 * math.log(1 + d))


assert abs(model(2) + 0.5) < 1e-3 and model(100) < -1


@figure("p7-09-slope-at-each-time", size=(FULL, 3.2), kind="graph",
        alt="The power of the time against the time from 0.5 to 500 seconds. A straight line stands at minus 0.5. The dots, hydrogen going out, begin at minus 0.34, lie near minus 0.47 up to 20 seconds and then drop to minus "
            "1.8. A computed curve stays at minus 0.5 up to 20 seconds and drops too. The squares, hydrogen going in, creep from minus 0.26 to minus 0.47.")
def slopes(c):
    page(c, FULL, 3.2)
    lg = math.log10
    f = ph.Frame(c, (-0.4, 2.8), (-2, 0), box=(1.6, 1.3, 10.0, 7.0))
    f.axes("", "", "", "", xticks=(0, 1, 2), xticklabels=("1", "10", "100"), yticks=(-2, -1.5, -1, -0.5, 0), over=0.12)
    powers(f, x=(-1, 0, 1, 2))
    names(c, f, "time, s", "power of the time", down=0.85, up=0.2)
    c.segment(f(-0.4, -0.5), f(2.8, -0.5), color="ink", width=1.2, dash="dashed")
    xs = [-0.4 + 0.01 * k for k in range(321)]
    xs = [x for x in xs if model(10**x) > -2]
    f.curve((xs, [model(10**x) for x in xs]), color="accent", width=2.2)
    for t, v in OUT:
        c.circle(f(lg(t), v), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
    for t, v in IN:
        square(c, *f(lg(t), v))
    c.circle((10.45, 4.4), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
    c.text((10.7, 4.4), STRUT + "H goes out", pos="right", gap=0)
    square(c, 10.45, 3.7)
    c.text((10.7, 3.7), STRUT + "H goes in", pos="right", gap=0)
    c.segment((10.25, 3.0), (10.65, 3.0), color="accent", width=2.2)
    c.text((10.75, 3.0), STRUT + "closed back,", pos="right", gap=0)
    c.text((10.75, 2.55), STRUT + "computed", pos="right", gap=0)
    c.text(f(2.8, -0.5), STRUT + "Cottrell", pos="right", gap=6)
