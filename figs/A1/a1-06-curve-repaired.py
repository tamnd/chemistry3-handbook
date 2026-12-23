"""A1, Chapter 6, fig:act-repaired. The points of 1955 with the curve for no ions and the curve corrected for the crowd."""

from _a1_06 import BOWER, RIGHT, STRUT, TWO, W, dot, page, titrated

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def ph_at(x, crowd):
    """The pH of the curve at x mL."""
    a, b = 3.0, 8.0
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if titrated(m, crowd)[0] < x else (a, m)
    return a


OFF = max(abs(ph_at(x, True) - y) for y, x in BOWER)
assert OFF < 0.0205, OFF


@figure("a1-06-curve-repaired", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The pH of phthalate against the millilitres of sodium hydroxide with nineteen measured dots. The dashed upper curve has the constants of the table. The solid lower curve is "
            "corrected for the crowd at each point and goes through all dots.")
def repaired(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0, 50), (4, 6.5), box=(1.4, 1.15, W - 0.5, 6.4))
    f.axes("", "", xticks=range(0, 51, 10), yticks=(4, 4.5, 5, 5.5, 6, 6.5), yticklabels=("4.0", "4.5", "5.0", "5.5", "6.0", "6.5"), grid=True)
    c.text((7.2, 0.3), STRUT + "sodium hydroxide, 0.1 mol/L, in mL", color="mutedtext")
    c.text((1.4, 6.85), "pH", pos="right", gap=0)
    xs = [k / 2 for k in range(1, 95)]
    c.path(f.pts(xs, [ph_at(x, False) for x in xs]), color=TWO, width=1.3, dash="dashed")
    xs = [x for x in xs if x <= 45.5]
    c.path(f.pts(xs, [ph_at(x, True) for x in xs]), color=RIGHT, width=1.7)
    for y, x in BOWER:
        dot(c, *f(x, y), "ink", 0.09)
    c.text(f(12, 5.32), STRUT + "constants for no ions", pos="above", color=TWO)
    c.text(f(33, 4.98), STRUT + "the same, corrected", pos="right", color=RIGHT)
    for x in (10, 25, 45):
        i = titrated(ph_at(x, True), True)[1]
        c.text(f(x + (2 if x == 10 else 0), 4.0) + (0, 0.42), rf"$I = {i:.3f}$", color="mutedtext")
