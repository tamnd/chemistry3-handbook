"""S15, Chapter 10, fig:lit-problem-graph-of-volume. Three lines without names."""

from _s15 import ONE, STRUT, TWO, page
from _s15_10 import MASS, VM, words

from chb.figlib import FULL, figure

from chb.figlib import physics as ph

LINES = (("A", "CH4", ONE, "15.5"), ("B", "O2", TWO, "7.7"), ("C", "CO2", "#15803D", "5.6"))
for _n, _g, _c, _v in LINES:
    assert f"{10 / MASS[_g] * VM:.1f}" == _v


@figure("s15-10-problem-graph-of-volume", size=(0.95 * FULL, 2.4), kind="graph",
        alt="Volume against mass for three gases. Three straight lines from zero to 10 g, marked A, B and C. At 10 g line A is at 15.5 L, line B at 7.7 L and line C at 5.6 L.")
def draw(c):
    page(c, 0.95 * FULL, 2.4)
    f = ph.Frame(c, (0, 11), (0, 17), box=(1.4, 1.2, 12.0, 5.7))
    f.axes("", r"\text{Volume (L)}", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 5, 10, 15), grid=True)
    for name, g, col, v in LINES:
        c.path([f(0, 0), f(10, 10 / MASS[g] * VM)], color=col, width=1.8)
        c.text(f(10.15, 10 / MASS[g] * VM), STRUT + name, pos="right", gap=0, color=col)
    words(c, 6.6, 0.35, "Mass (g)")
