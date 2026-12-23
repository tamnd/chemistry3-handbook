"""A1, Chapter 12, fig:elc-problem-fluoride. Four standards of fluoride and their line."""

from _a1_12 import RIGHT, STRUT, W, dot, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = ((-5, 175.1), (-4, 117.9), (-3, 60.2), (-2, 2.7))
SLOPE = sum((x + 3.5) * y for x, y in POINTS) / 5
MIDDLE = sum(y for _, y in POINTS) / 4
assert f"{SLOPE:.2f}" == "-57.49"


@figure("a1-12-problem-fluoride", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Four dots on a falling straight line, on an axis with powers of ten: 175.1 mV at 0.00001 mol/L, 117.9 at 0.0001, 60.2 at 0.001 and 2.7 at 0.01. Fine lines stand at 2, 3, 4 up to 9 in each power "
            "of ten.")
def fluoride(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-5.2, -1.8), (0, 190), box=(1.6, 1.1, W - 0.6, 6.5))
    for e in range(-5, -1):
        for d in range(1, 10):
            x = e + math.log10(d)
            if x < -1.8:
                c.segment(f(x, 0), f(x, 190), color="light", width=0.9 if d == 1 else 0.4, layer=0)
    for y in range(10, 191, 10):
        c.segment(f(-5.2, y), f(-1.8, y), color="light", width=0.4, layer=0)
    f.axes("", "", xticks=range(-5, -1), xticklabels=[f"$10^{{{e}}}$" for e in range(-5, -1)], yticks=range(0, 181, 20))
    c.text((W - 0.6, 0.3), STRUT + "fluoride in mol/L", pos="left", gap=0)
    c.text((1.6, 7.0), "mV", pos="right", gap=0)
    c.path(f.fn(lambda x: MIDDLE + SLOPE * (x + 3.5), -5.1, -1.97), color=RIGHT, width=1.6)
    for x, y in POINTS:
        dot(c, *f(x, y), RIGHT, 0.13)
