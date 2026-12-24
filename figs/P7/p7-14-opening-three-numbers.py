"""P7, Chapter 14, fig:abs-opening-three-numbers. One electrode, three numbers."""

from _p7 import page
from _p7_14 import LEFT, EV, graph, say

from chb.figlib import FULL, MARK, figure

ROWS = ((LEFT["cluster"] / EV, 8 / EV, "from groups of ions and water"), (4.42, 0.09, "computed, after the correction"), (4.44, 0.02, "measured, with a liquid surface"))
assert [round(v, 2) for v, _, _ in ROWS] == [4.28, 4.42, 4.44] and round(ROWS[0][1], 2) == 0.08


@figure("p7-14-opening-three-numbers", size=(FULL, 2.1), kind="graph",
        alt="Three dots with bars on a scale in volts from 4.1 to 4.6. From groups of ions and water: 4.28 with a bar of 0.08 to each side. Computed after the correction: 4.42 with 0.09. "
            "Measured with a liquid surface: 4.44 with 0.02.")
def three(c):
    page(c, FULL, 2.1)
    f = graph(c, (4.1, 4.6), (0, 3), (5.7, 1.25, 12.9, 4.9), (4.1, 4.2, 4.3, 4.4, 4.5, 4.6), (), "absolute potential of the hydrogen electrode, V")
    for k, (v, e, name) in enumerate(ROWS):
        y = 2.5 - k
        a, b = f(v - e, y), f(v + e, y)
        c.segment(a, b, width=1.6, color="accent")
        for p in (a, b):
            c.segment((p[0], p[1] - 0.12), (p[0], p[1] + 0.12), width=1.2, color="accent")
        c.circle(f(v, y), 0.1, color="accent", fill="accent", layer=MARK)
        say(c, (f(v, y)[0], a[1] + 0.12), f"{v:.2f}", pos="above", gap=1)
        c.text((0.3, a[1]), r"\strut " + name, pos="right", gap=0)
