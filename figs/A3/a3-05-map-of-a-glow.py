"""A3, Chapter 5, fig:glw-map. A map of the glow of two substances, a model."""

from _a3_05 import DISTURB, FILL, FULL, GLOW, cos, cross, graph, hills, log, page, pi, quinine_map, sin, sqrt, words

from chb.figlib import figure


@figure("a3-05-map-of-a-glow", size=(FULL, 3.6), kind="graph",
        alt="A map with the light that comes out from 355 to 580 nanometres on the flat axis and the light that goes in from "
            "210 to 400 on the upright axis. Q, in blue lines of equal height, has two hills at 450 nanometres out, one at "
            "250 in and one at 347.5 in. R, in orange lines, has one hill at 410 out and 335 in, and its foot reaches into "
            "the upper hill of Q. A cross marks the pair 350 in and 450 out.")
def fig(c):
    page(c, FULL, 3.6)
    f = graph(c, (1.6, 1.4, 10.6, 8.0), (355, 580), (210, 400), (400, 450, 500, 550), (250, 300, 350, 400), "light out / nm", "light in / nm", grid=False)
    levels = (0.1, 0.3, 0.5, 0.7, 0.9)
    hills(c, f, quinine_map, levels, GLOW, (356, 579, 211, 409))
    for k, level in enumerate(levels):
        line = [(f(410 + 22 * r * cos(t), 335 + 18 * r * sin(t))) for r in [sqrt(-2 * log(level))] for t in [i * pi / 40 for i in range(80)]]
        c.path(line, closed=True, color=DISTURB, width=1.1, dash="dashed", layer=FILL)
    p = f(450, 350)
    cross(c, *p, r=0.22, colour="ink", width=2.2)
    words(c, *f(542, 340), "Q", color=GLOW)
    words(c, *f(542, 250), "Q", color=GLOW)
    words(c, *f(367, 366), "R", color=DISTURB)
    words(c, 10.8, 6.6, "the cross:", "350 nm in,", "450 nm out", pos="right")
    words(c, 10.8, 4.6, "each line:", "one height", pos="right", color="mutedtext")
    words(c, 10.8, 2.2, "a model", pos="right", color="mutedtext")
