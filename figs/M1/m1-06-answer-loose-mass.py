"""M1, Chapter 6, fig:gel-answer-loose-mass. The two readings."""

from _m1_06 import ONE, TWO, dot, graph, loose, page, words

from chb.figlib import FULL, figure


@figure("m1-06-answer-loose-mass", size=(FULL, 2.6), kind="graph",
        alt="The curve of the loose share, with two dotted ways. From 20 percent the way goes to 0.63 on the lower axis, and from 2 percent it goes to 0.79.")
def answer_loose_mass(c):
    page(c, FULL, 2.6)
    f = graph(c, (0.5, 0.9), (0, 100), (1.3, 1.25, 12.8, 5.85), [0.5, 0.6, 0.7, 0.8, 0.9], range(0, 101, 20), "conversion of the arms", "loose share of the mass, percent")
    c.path([f(0.5 + k / 250, 100 * ((0.5 - k / 250) / (0.5 + k / 250)) ** 3) for k in range(101)], color=ONE, width=2.2)
    for s, want in ((20, 0.631), (2, 0.787)):
        p = 1 / (1 + (s / 100) ** (1 / 3))
        assert abs(p - want) < 0.001
        c.path([f(0.5, s), f(p, s), f(p, 0)], color=TWO, width=1.4, dash="dotted")
        dot(c, f(p, s), "circle", TWO, 0.1)
        words(c, f(p, 0)[0] + 0.12, f(0, s)[1] + 0.35, f"{s} percent at {p:.2f}", TWO, "right")
