"""A3, Chapter 5, fig:glw-answer-map. The map of the mixture with the pairs of its spots."""

from _a3_05 import BACK, DISTURB, GLOW, NARROW, ball, cos, graph, log, page, pi, sin, sqrt, tint, words

from chb.figlib import figure


@figure("a3-05-answer-map", size=(NARROW, 2.9), kind="graph",
        alt="The same map with three spots. Dashed lines lead from X to 340 nanometres out and 280 in, and from Z to 450 out "
            "and 350 in. An orange line joins Y and Z, which stand one over the other at 450 out.")
def fig(c):
    page(c, NARROW, 2.9)
    f = graph(c, (1.5, 1.4, 9.0, 6.4), (300, 500), (250, 380), (300, 340, 400, 450, 500), (250, 280, 310, 350, 380), "light out / nm", "light in / nm", grid=False)
    for name, u, v, su, sv in (("X", 340, 280, 13, 9), ("Y", 450, 280, 16, 8), ("Z", 450, 350, 16, 11)):
        for k, level in enumerate((0.1, 0.3, 0.6, 0.85)):
            r = sqrt(-2 * log(level))
            c.path([f(u + su * r * cos(i * pi / 40), v + sv * r * sin(i * pi / 40)) for i in range(80)], closed=True, color=GLOW, width=0.9, fill=tint(GLOW, 0.9 - 0.15 * k), layer=BACK)
        ball(c, *f(u, v), 0.08, color="ink")
        words(c, f(u, v)[0] + 0.3, f(u, v)[1] + 0.28, name)
    for u, v in ((340, 280), (450, 350)):
        c.segment(f(300, v), f(u, v), color="ink", width=0.9, dash="dashed")
        c.segment(f(u, 250), f(u, v), color="ink", width=0.9, dash="dashed")
    c.segment(f(450, 280), f(450, 350), color=DISTURB, width=2.0)
    words(c, 9.3, 5.2, "one light out,", "two ways in:", "perhaps one", "substance", pos="right", color=DISTURB)
