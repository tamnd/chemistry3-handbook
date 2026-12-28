"""T2, Chapter 10, fig:abx-problem-two-towers. The share in the gas against the height for two towers of 4 m with less and with more water."""

from _t2 import MOLECULES, page, words
from _t2_10 import graph, left, profile

from chb.figlib import FULL, figure

TOWERS = {"A": profile(0.8, 4.0), "B": profile(2.0, 4.0)}
assert round(100 * TOWERS["A"][-1][1], 2) == 0.47 and round(100 * TOWERS["B"][-1][1], 3) == 0.036


@figure("t2-10-problem-two-towers", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of the share in the gas against the height. In tower A it falls nearly along a straight line from 2 percent "
            "to 0.47 percent at the top. In tower B it falls fast in the lowest two metres and is near zero at the top.")
def views(c):
    page(c, FULL, 3.1)
    for i, (n, p) in enumerate(TOWERS.items()):
        x = 1.4 + 6.4 * i
        g = graph(c, (x, 1.5, x + 4.9, 6.3), (0, 4), (0, 2), [0, 1, 2, 3, 4], [0, 0.5, 1, 1.5, 2], "height over the bottom in m", "share in percent")
        c.path([g(z, 100 * y) for z, y, _ in p], color=MOLECULES, width=2.0)
        c.path([g(z, 100 * s) for z, _, s in p], color=MOLECULES, width=1.4, dash="dashed")
        words(c, *g(3.4, 1.75), f"tower {n}")
    c.text(g(0.75, 1.3), "$y$", pos="right", gap=4, color=MOLECULES)
    c.text(g(0.55, 0.45), "$y^*$", pos="left", gap=6, color=MOLECULES)
