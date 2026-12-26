"""T2, Chapter 9, fig:dst-error-more-reflux-is-better. Stages and heat of our column against the reflux ratio."""

from _t2 import says
from _t2_09 import FULL, HEAT, MOLECULES, Column, dot, graph, least, page, words

from chb.figlib import figure

R = least()[0]
heat = lambda r: 16 * (r + 1)                                                                      # noqa: E731
FIVE, TEN = Column(5).n, Column(10).n
assert round(FIVE - TEN, 1) == 0.7 and round(heat(10) / heat(5), 1) == 1.8


@figure("t2-09-error-more-reflux-is-better", size=(FULL, 3.4), kind="graph",
        alt="Two pictures with the same axis of the reflux ratio up to 10. On the left the stages fall steeply at first and hardly at all from 5 to "
            "10, from 7.8 to 7.1. On the right the heat climbs as a straight line from 96 kilojoules at 5 to 176 at 10.")
def views(c):
    page(c, FULL, 3.4)
    ticks = [0, 2, 4, 6, 8, 10]
    g = graph(c, (1.2, 1.4, 6.0, 7.2), (0, 10.4), (0, 22), ticks, [0, 5, 10, 15, 20], "reflux ratio $R$", "stages")
    h = graph(c, (7.9, 1.4, 12.7, 7.2), (0, 10.4), (0, 200), ticks, [0, 50, 100, 150, 200], "reflux ratio $R$", "heat in kJ for a mole of feed")
    rs = [1.13 + 0.005 * k for k in range(100)] + [1.63 + 0.03 * k for k in range(293)]
    c.path([g(r, Column(r).n) for r in rs if Column(r).n < 22 and r <= 10.4], color=MOLECULES, width=1.8)
    c.path([h(R, heat(R)), h(10.4, heat(10.4))], color=HEAT, width=1.8)
    for r, n in ((5, FIVE), (10, TEN)):
        dot(c, g(r, n))
        dot(c, h(r, heat(r)))
        words(c, g(r, n)[0], g(r, n)[1] + 0.35, f"{n:.1f}")
        words(c, h(r, heat(r))[0] - 0.12, h(r, heat(r))[1] + 0.25, f"{heat(r):.0f}", pos="left")
    words(c, *g(3.4, 16), "0.7 of a stage less", pos="right")
    words(c, *h(3.4, 30), "1.8 times the heat", pos="right")
    says(c, 13.2, 8.1, "computed")
