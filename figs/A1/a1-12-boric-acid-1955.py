"""A1, Chapter 12, fig:elc-boric. The titration of boric acid of 1955: the pH, and the last eight points after the sum."""

from _a1_12 import ANALYTE, RIGHT, STRUT, TITRANT, borate, dot, gran, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALL = borate()
LAST = [(v, 1e9 * y) for v, y in gran(ALL[-8:])]
END, STEEP = ruler(LAST)
assert len(ALL) == 23 and f"{END:.2f}" == "50.04"


@figure("a1-12-boric-acid-1955", size=(FULL, 2.7), panels=2, aspect="auto", kind="graph",
        alt="Left: 23 dots of the pH from 8.0 at 3.9 mL to 10.2 at 46.2 mL. They rise slowly, with no cliff. Right: the last eight points after the sum fall on a straight line from 10.9 to 2.9, and the "
            "line meets the axis at 50.0 mL.")
def boric(a, b):
    a.view(-1.4, 6.5, -1.1, 6.0)
    f = ph.Frame(a, (0, 60), (7, 11), box=(0, 0, 6.0, 5.1))
    f.axes("", "", xticks=range(0, 61, 10), yticks=range(7, 12), grid=True)
    for v, p in ALL:
        dot(a, *f(v, p), ANALYTE, 0.1)
    a.text((0, 5.65), "pH", pos="right", gap=0)
    a.text((6.0, -0.85), STRUT + "base in mL", pos="left", gap=0)
    b.view(-1.4, 6.5, -1.1, 6.0)
    g = ph.Frame(b, (30, 55), (0, 14), box=(0, 0, 6.0, 5.1))
    g.axes("", "", xticks=range(30, 56, 5), yticks=range(0, 15, 2), grid=True)
    b.path(g.fn(lambda v: STEEP * (v - END), 32.5, END), color=RIGHT, width=1.6)
    for v, y in LAST:
        dot(b, *g(v, y), RIGHT, 0.11)
    b.circle(g(END, 0), 0.16, n=28, color=TITRANT, width=1.6)
    b.text(g(END, 0), STRUT + "50.0", pos="above right", gap=6, color=TITRANT)
    b.text((0, 5.65), STRUT + r"$V \cdot 10^{-\mathrm{pH}}$ in $10^{-9}$ mL", pos="right", gap=0)
    b.text((6.0, -0.85), STRUT + "base in mL", pos="left", gap=0)
