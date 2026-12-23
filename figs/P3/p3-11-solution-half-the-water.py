"""P3, Chapter 11, fig:osm-solution-half. The pressure on sea water while half of its water is pressed out."""

import math

from _p3_11 import BRINE, HEAT, curve, draw, graph, page, tint, words

from chb.figlib import WIDE, figure

FIRST = 25.6


@figure("p3-11-solution-half-the-water", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="Pressure in bar against the share of the water that has been pressed out, from 0 to a half. The curve climbs from 25.6 to 51.2 bar, and the area under it is filled. A dashed line at 51.2 bar over the whole width bounds a larger area.")
def half(c):
    page(c, WIDE, 3.1)
    f = graph(c, (0, 0.6), (0, 60), (1.3, 1.25, 10.2, 6.9), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [0, 10, 20, 30, 40, 50, 60], "share of the water that has been pressed out", "pressure in bar", left=1.0)
    def push(r):
        return FIRST / (1 - r)
    pts = curve(push, 0, 0.5)
    kwh = 1e5 / 3.6e6
    assert round(FIRST * math.log(2) / 0.5 * kwh, 2) == 0.99 and round(2 * FIRST * kwh, 2) == 1.42
    c.path([tuple(f(0, 0)), *[tuple(f(*p)) for p in pts], tuple(f(0.5, 0))], closed=True, fill=tint(BRINE, 0.7), color=None)
    c.path([*[tuple(f(*p)) for p in pts], tuple(f(0, 2 * FIRST))], closed=True, fill=tint(HEAT, 0.86), color=None)
    draw(c, f, pts, BRINE, 2.2)
    draw(c, f, [(0, 2 * FIRST), (0.5, 2 * FIRST)], HEAT, 1.6, "dashed")
    draw(c, f, [(0.5, 0), (0.5, 2 * FIRST)], "ink", 1.0)
    words(c, *f(0.25, 15), "least work: 0.99 kWh for 1 m³", BRINE)
    words(c, *f(0.17, 43), "lost with one single pressure", HEAT)
    words(c, *f(0.25, 55), r"$2\,\Pi_0$: 1.42 kWh for 1 m³", HEAT)
