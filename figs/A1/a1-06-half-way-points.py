"""A1, Chapter 6, fig:act-half-way. The nineteen points of 1955 and the curve with the constants of the table."""

from _a1_06 import BOWER, STRUT, TWO, W, dot, page, titrated

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-half-way-points", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The pH of phthalate against the millilitres of sodium hydroxide. Nineteen dots rise from 4.1 to 5.9. The curve computed with the constants of the table lies above all of "
            "them, at 25 mL by 0.33.")
def points(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0, 50), (4, 6.5), box=(1.4, 1.15, W - 0.5, 6.4))
    f.axes("", "", xticks=range(0, 51, 10), yticks=(4, 4.5, 5, 5.5, 6, 6.5), yticklabels=("4.0", "4.5", "5.0", "5.5", "6.0", "6.5"), grid=True)
    c.text((7.2, 0.3), STRUT + "sodium hydroxide, 0.1 mol/L, in mL", color="mutedtext")
    c.text((1.4, 6.85), "pH", pos="right", gap=0)
    way = [(titrated(4 + k / 100, False)[0], 4 + k / 100) for k in range(0, 240)]
    way = [(x, y) for x, y in way if 0 <= x <= 47.5]
    c.path(f.pts(*zip(*way, strict=True)), color=TWO, width=1.6)
    for y, x in BOWER:
        dot(c, *f(x, y), "ink", 0.09)
    at = lambda v, k: (min(way, key=lambda q: abs(q[0] - v))[1])
    top = at(25, 0)
    assert abs(top - 5.41) < 0.02
    c.arrow(f(25, top - 0.03), f(25, 5.12), color="ink", width=1.0, both=True)
    c.text(f(25.6, 5.26), "0.33", pos="right", gap=1)
    c.text(f(11, 5.32), STRUT + "with the constants of the table", pos="above", color=TWO)
    c.text(f(33, 4.95), STRUT + "measured in 1955", pos="right")
