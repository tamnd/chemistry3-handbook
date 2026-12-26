"""M1, Chapter 6, fig:gel-check-bond-or-weak. Four samples that get warm."""

import math

from _m1_06 import ONE, THREE, TWO, WRONG, graph, page, words

from chb.figlib import FULL, figure


@figure("m1-06-check-bond-or-weak", size=(FULL, 2.8), kind="graph",
        alt="How stiff a sample is, in factors of a thousand, against the temperature from 0 to 250 degrees. K is stiff, falls a little and drops to the bottom near 200 degrees. L is stiff, falls near 120 degrees to a flat part and stays there. M is soft and drops to the bottom at about 35 degrees. N is flat at a middle height from left to right.")
def check_bond_or_weak(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 250), (0, 10), (1.5, 1.25, 12.9, 6.3), range(0, 251, 50), [], "temperature, °C", "how stiff (factors of ten)", grid=False)
    step = lambda t, t0, w: 1 / (1 + math.exp((t - t0) / w))
    curves = [(lambda t: 0.3 + 8.0 * step(t, 200, 3) + 0.9 * step(t, 90, 12), ONE, "solid", "K", (30, 9.75)), (lambda t: 5.4 + 2.9 * step(t, 120, 7), TWO, "solid", "L", (225, 5.95)),
              (lambda t: 0.3 + 2.4 * step(t, 34, 1.6), WRONG, "dashed", "M", (18, 3.2)), (lambda t: 4.2, THREE, "dashed", "N", (225, 3.7))]
    for g, ink, dash, name, at in curves:
        c.path([f(t, g(t)) for t in range(251)], color=ink, width=2.2, dash=dash)
        words(c, *f(*at), name, ink)
    words(c, 1.4, f(0, 9)[1], "stiff", pos="left")
    words(c, 1.4, f(0, 0.4)[1], "liquid", pos="left")
