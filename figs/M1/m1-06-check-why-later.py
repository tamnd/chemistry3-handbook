"""M1, Chapter 6, fig:gel-check-why-later. Four invented mixtures."""

from _m1_06 import ONE, TWO, dot, graph, numbers, page, words

from chb.figlib import FULL, figure


@figure("m1-06-check-why-later", size=(FULL, 2.4), kind="graph",
        alt="Pairs of marks for four mixtures D, E, F and G. Conversion at the gel point by the count and in the experiment: D 0.71 and 0.72. E 0.58 and 0.64. F 0.50 and 0.53. G 0.58 and 0.72.")
def check_why_later(c):
    page(c, FULL, 2.4)
    f = graph(c, (0, 4), (0.4, 0.8), (1.5, 0.95, 9.4, 5.3), [], [0.4, 0.5, 0.6, 0.7, 0.8], "", "conversion at the gel point")
    for k, (a, b) in enumerate([(0.71, 0.72), (0.58, 0.64), (0.50, 0.53), (0.58, 0.72)]):
        x = 0.5 + k
        words(c, f(x, 0)[0], 0.55, "DEFG"[k])
        for dx, v, kind, ink in ((-0.13, a, "circle", ONE), (0.13, b, "square", TWO)):
            dot(c, f(x + dx, v), kind, ink, 0.12)
            c.text((f(x + dx, 0)[0], f(0, v)[1] + (-0.36 if ink == ONE else 0.38)), f"{v:.2f}", pos="center", color=ink, gap=0)
    dot(c, (9.9, 3.9), "circle", ONE, 0.12)
    words(c, 10.2, 3.9, "by the count", ONE, "right")
    dot(c, (9.9, 3.3), "square", TWO, 0.12)
    words(c, 10.2, 3.3, "in the experiment", TWO, "right")
    words(c, 9.8, 2.6, "invented numbers", pos="right", colour="mutedtext")
