"""S15, Chapter 10, fig:lit-solution-graph. The three lines with names and the points for 10 g."""

from _s15 import ONE, STRUT, TWO, page
from _s15_10 import F, MASS, VM, words

from chb.figlib import FULL, figure

from chb.figlib import physics as ph

LINES = (("A", "CH4", ONE, "15.5"), ("B", "O2", TWO, "7.7"), ("C", "CO2", "#15803D", "5.6"))
for _n, _g, _c, _v in LINES:
    assert f"{10 / MASS[_g] * VM:.1f}" == _v


@figure("s15-10-solution-graph", size=(0.95 * FULL, 2.4), kind="graph",
        alt="The three lines with their names. At 10 g methane has 15.5 L, oxygen has 7.7 L and carbon dioxide has 5.6 L.")
def draw(c):
    page(c, 0.95 * FULL, 2.4)
    f = ph.Frame(c, (0, 12.5), (0, 17), box=(1.4, 1.2, 12.0, 5.7))
    f.axes("", r"\text{Volume (L)}", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 5, 10, 15), grid=True)
    for name, g, col, v in LINES:
        y = 10 / MASS[g] * VM
        c.path([f(0, 0), f(10, y)], color=col, width=1.8)
        c.circle(f(10, y), 0.09, color=col, fill=col, width=0.5)
        c.text(f(10.2, y), STRUT + f"{name}: {F[g]}", pos="right", gap=0, color=col)
        c.text(f(9.8, y - (0.35 if name == "C" else -0.2)), STRUT + f"{v} L", pos="below left" if name == "C" else "above left", gap=0, color=col)
    words(c, 6.6, 0.35, "Mass (g)")
