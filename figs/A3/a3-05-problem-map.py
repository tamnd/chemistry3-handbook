"""A3, Chapter 5, fig:glw-problem-map. The map of a mixture with three spots, a model."""

from _a3_05 import BACK, GLOW, NARROW, cos, graph, log, page, pi, sin, sqrt, tint, words

from chb.figlib import figure


@figure("a3-05-problem-map", size=(NARROW, 2.9), kind="graph",
        alt="A map with the light that comes out from 300 to 500 nanometres on the flat axis and the light that goes in from "
            "250 to 380 on the upright axis. Three spots of lines of equal height: X at 340 out and 280 in, Y at 450 out and "
            "280 in, Z at 450 out and 350 in.")
def fig(c):
    page(c, NARROW, 2.9)
    f = graph(c, (1.5, 1.4, 9.0, 6.4), (300, 500), (250, 380), (300, 350, 400, 450, 500), (250, 280, 310, 350, 380), "light out / nm", "light in / nm", grid=False)
    for name, u, v, su, sv in (("X", 340, 280, 13, 9), ("Y", 450, 280, 16, 8), ("Z", 450, 350, 16, 11)):
        for k, level in enumerate((0.1, 0.3, 0.6, 0.85)):
            r = sqrt(-2 * log(level))
            c.path([f(u + su * r * cos(i * pi / 40), v + sv * r * sin(i * pi / 40)) for i in range(80)], closed=True, color=GLOW, width=0.9, fill=tint(GLOW, 0.9 - 0.15 * k), layer=BACK)
        words(c, *f(u, v), name)
    words(c, 9.3, 1.9, "a model", pos="right", color="mutedtext")
