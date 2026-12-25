"""M1, Chapter 10: error control is faster."""

import math

from _m1_10 import ONE, TWO, WRONG, cross, dot, graph, lines, page, words

from chb.figlib import FULL, figure


H = 2.35


@figure("m1-10-error-control-is-faster", size=(FULL, H), aspect="auto", kind="graph",
        alt="Conversion against the time from 0 to 12 hours. The growth without control reaches one half after 1.1 hours, the controlled one after 5.7 hours. A dashed curve that rises even faster is "
            "struck out.")
def faster(c):
    page(c, FULL, H)
    f = graph(c, (0, 12), (0, 1), (1.4, 1.2, 9.6, 5.1), (0, 2, 4, 6, 8, 10, 12), (0, 0.5, 1), "time in hours", "conversion")
    rate = 1281 * 1.33e-7 * 3600
    assert round(math.log(2) / rate, 2) == 1.13 and round(5 * math.log(2) / rate, 2) == 5.65
    f.curve(lambda t: 1 - math.exp(-rate * t), 0, 12, color=TWO, width=1.9, n=200)
    f.curve(lambda t: 1 - math.exp(-rate * t / 5), 0, 12, color=ONE, width=1.9, n=100)
    f.curve(lambda t: 1 - math.exp(-4 * rate * t), 0, 1.4, color=WRONG, width=1.4, dash="dashed", n=100)
    cross(c, *f(0.32, 1 - math.exp(-4 * rate * 0.32)), r=0.2)
    dot(c, f(1.13, 0.5), colour=TWO)
    dot(c, f(5.65, 0.5))
    words(c, 9.95, f(0, 1)[1], "ordinary radicals", TWO, "right")
    lines(c, 9.95, f(0, 1 - math.exp(-rate * 12 / 5))[1] - 0.15, ("controlled, with a fifth", "of the radicals"), ONE, "right")
