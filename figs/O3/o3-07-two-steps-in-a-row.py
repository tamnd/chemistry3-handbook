"""O3, Chapter 7, fig:ham-in-a-row. A model of two steps in a row: the waiting times add, and the lower line decides."""

import numpy as np
from _o3_07 import FULL, IN, OUT, RATE_NAME, SIGMA_NAME, figure, graph, lg, line, model, page, say


@figure("o3-07-two-steps-in-a-row", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A model: two dashed lines that cross at zero, one with the slope plus 2 and one with minus 1. The solid curve follows the "
            "rising line at the left and the falling line at the right, and it opens downwards.")
def two_steps(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.3, 1.1, 9.0, 6.55), (-0.8, 0.8), (-1.5, 1), SIGMA_NAME, RATE_NAME, [-0.8, -0.4, 0, 0.4, 0.8], [-1, 0, 1], yd=0, grid=False)
    first, second = (2, lg(2)), (-1, lg(2))
    line(c, f, *first, -0.8, 0.34, IN, 1.2, "dashed")
    line(c, f, *second, -0.68, 0.8, OUT, 1.2, "dashed")
    xs = np.linspace(-0.8, 0.8, 90)
    c.path([tuple(f(x, -lg(10 ** -(first[0] * x + first[1]) + 10 ** -(second[0] * x + second[1])))) for x in xs], color="ink", width=2.0)
    say(c, 9.5, 5.6, "step 1, slope $+2$", IN, "right")
    say(c, 9.5, 5.15, "slow for pushing guests", "mutedtext", "right")
    say(c, 9.5, 4.1, "step 2, slope $-1$", OUT, "right")
    say(c, 9.5, 3.65, "slow for pulling guests", "mutedtext", "right")
    say(c, 9.5, 2.6, "both in a row", "ink", "right")
    say(c, 9.5, 2.15, "the lower line decides", "mutedtext", "right")
    model(c, 13.2, 0.4)
