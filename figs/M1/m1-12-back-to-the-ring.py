"""M1, Chapter 12, fig:rop-back. How much polylactide is a ring again at 140 degrees, and how much of the ring is meso."""

from _m1_12 import FULL, ONE, TWO, W, dot, figure, graph, page, says, words

BACK = ((1, 96), (2, 98))
MESO = ((1, 0.7), (5, 3.6))


@figure("m1-12-back-to-the-ring", size=(FULL, 2.35), kind="graph",
        alt="Percent against time in hours, from 0 to 5. Two full points: 96 percent of the polylactide is lactide after 1 hour and 98 percent after 2 hours. Two open points: 0.7 percent of the lactide is meso after 1 hour and 3.6 percent after 5 hours.")
def f(c):
    page(c, FULL, 2.35)
    x0, y0, x1, y1 = 1.3, 1.35, W - 0.4, 5.25
    p = graph(c, (0, 5.3), (0, 105), (x0, y0, x1, y1), (0, 1, 2, 3, 4, 5), (0, 25, 50, 75, 100), "time at 140 °C, hours", "percent")
    c.segment(p(1, 0.7), p(5, 3.6), color=TWO, width=1.0, dash="dashed")
    c.segment(p(0, 0), p(1, 96), color=ONE, width=1.0, dash="dashed")
    c.segment(p(1, 96), p(2, 98), color=ONE, width=1.0, dash="dashed")
    for t, s in BACK:
        dot(c, p(t, s))
    for t, s in MESO:
        dot(c, p(t, s), "open", TWO)
    words(c, *p(1.06, 85), "96", ONE, "right")
    words(c, *p(2, 88), "98", ONE)
    words(c, *p(2.2, 88), "polylactide that is a ring again", ONE, "right")
    words(c, *p(1, 10.5), "0.7", TWO)
    words(c, *p(5, 13.5), "3.6", TWO)
    words(c, *p(3, 13.5), "rings that are now " + r"\textit{meso}", TWO)
    says(c, W - 0.4, y1 + 0.3, "measured")
