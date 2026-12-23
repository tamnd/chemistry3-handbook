"""A1, Chapter 12, fig:elc-slope-temperature. The slope against the temperature, and the line at three temperatures."""

from _a1_12 import ANALYTE, RIGHT, STRUT, TITRANT, dot, slope

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert [f"{slope(t):.2f}" for t in (0, 5, 25, 55)] == ["54.20", "55.19", "59.16", "65.11"]


@figure("a1-12-slope-with-temperature", size=(FULL, 2.5), panels=2, aspect="auto", kind="graph",
        alt="Left: a straight rising line, from 54.2 mV at 0 degrees to 65.1 mV at 55 degrees, with dots at 5, 25 and 55 degrees. Right: three falling lines for 5, 25 and 55 degrees that cross at "
            "pH 7 and 0 mV.")
def warm(a, b):
    a.view(-1.5, 6.4, -1.1, 5.9)
    f = ph.Frame(a, (0, 60), (50, 70), box=(0, 0, 5.9, 5.0))
    f.axes("", "", xticks=range(0, 61, 10), yticks=(50, 55, 60, 65, 70))
    a.path(f.fn(slope, 0, 55), color=RIGHT, width=1.8)
    for t, w in ((5, "55.19"), (25, "59.16"), (55, "65.11")):
        dot(a, *f(t, slope(t)), RIGHT, 0.11)
        a.text(f(t, slope(t)), w, pos="below right", gap=3)
    a.text((0, 5.55), STRUT + "slope in mV for one unit", pos="right", gap=0)
    a.text((5.9, -0.85), STRUT + "°C", pos="left", gap=0)
    b.view(-1.5, 6.4, -1.1, 5.9)
    g = ph.Frame(b, (0, 14), (-500, 500), box=(0, 0, 5.9, 5.0))
    g.axes("", "", xticks=(0, 4, 7, 10, 14), yticks=(-400, -200, 0, 200, 400))
    for t, ink, dash in ((5, ANALYTE, "dashed"), (25, "ink", "solid"), (55, TITRANT, "solid")):
        b.path(g.fn(lambda p, t=t: slope(t) * (7 - p), 0, 14), color=ink, width=1.5, dash=dash)
    b.text(g(3.0, 330), STRUT + "55 °C", pos="right", color=TITRANT)
    b.text(g(12.3, -190), STRUT + "5 °C", color=ANALYTE)
    dot(b, *g(7, 0), "ink", 0.1)
    b.text((0, 5.55), "mV", pos="right", gap=0)
    b.text((5.9, -0.85), "pH", pos="left", gap=0)
