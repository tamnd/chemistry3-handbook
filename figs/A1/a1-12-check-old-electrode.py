"""A1, Chapter 12, fig:elc-check-old. Three sticks for the check."""

from _a1_12 import ANALYTE, RIGHT, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STICKS = (("A", 58.3, 7.7, TITRANT, "dashed"), ("B", 58.8, 7.0, RIGHT, "solid"), ("C", 47.0, 7.0, ANALYTE, "dotted"))


@figure("a1-12-check-old-electrode", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three falling lines. A and B are parallel, B crosses zero at pH 7.0 and A at 7.7. C also crosses zero at 7.0 and is less steep: 188 mV at pH 3, where B has 235 mV.")
def old(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (2, 11), (-200, 300), box=(1.6, 0.95, W - 0.7, 5.75))
    f.axes("", "", xticks=range(2, 12), yticks=(-200, -100, 0, 100, 200, 300))
    c.path([f(2, 0), f(11, 0)], color="ink", width=0.9)
    c.text((W - 0.7, 0.2), "pH", pos="left", gap=0)
    c.text((1.6, 6.2), "mV", pos="right", gap=0)
    for name, s, z, ink, dash in STICKS:
        c.path(f.fn(lambda p, s=s, z=z: s * (z - p), 3, 10), color=ink, width=1.8, dash=dash)
        x, y = f(3, s * (z - 3))
        c.text((x - 0.12, y), STRUT + name, pos="left", gap=0, color=ink)
