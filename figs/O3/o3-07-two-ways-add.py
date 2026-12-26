"""O3, Chapter 7, fig:ham-two-ways. A model of two ways side by side: the rates add, and the higher line decides."""

import numpy as np
from _o3_07 import FULL, IN, OUT, RATE_NAME, SIGMA_NAME, figure, graph, lg, line, model, page, say


@figure("o3-07-two-ways-add", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A model: two dashed lines that cross at zero, one with the slope minus 2 and one with plus 1. The solid curve of their sum "
            "follows the falling line at the left and the rising line at the right, and it opens upwards.")
def two_ways(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.3, 1.1, 9.0, 6.55), (-0.8, 0.8), (-1, 1.5), SIGMA_NAME, RATE_NAME, [-0.8, -0.4, 0, 0.4, 0.8], [-1, 0, 1], yd=0, grid=False)
    first, second = (-2, -lg(2)), (1, -lg(2))
    line(c, f, *first, -0.8, 0.34, OUT, 1.2, "dashed")
    line(c, f, *second, -0.68, 0.8, IN, 1.2, "dashed")
    xs = np.linspace(-0.8, 0.8, 90)
    c.path([tuple(f(x, lg(10 ** (first[0] * x + first[1]) + 10 ** (second[0] * x + second[1])))) for x in xs], color="ink", width=2.0)
    say(c, 9.5, 5.6, "way 1, slope $-2$", OUT, "right")
    say(c, 9.5, 5.15, "chlorine leaves first", "mutedtext", "right")
    say(c, 9.5, 4.1, "way 2, slope $+1$", IN, "right")
    say(c, 9.5, 3.65, "the partner comes in", "mutedtext", "right")
    say(c, 9.5, 2.6, "both together", "ink", "right")
    say(c, 9.5, 2.15, "the higher line decides", "mutedtext", "right")
    model(c, 13.2, 0.4)
