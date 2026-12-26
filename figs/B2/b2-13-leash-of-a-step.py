"""B2, Chapter 13, leash of a step."""

import math

from _b2_13 import DOWN, GATE, GREY, UP, curve, dot, graph, page, words
from _b2_numbers import BODY, R, step

from chb.figlib import FULL, figure

H = 2.6


@figure("b2-13-leash-of-a-step", size=(FULL, H), kind="graph",
        alt="Left: a straight line that falls from 1 to 0 while Q over K prime grows from 0 to 1. Step 3 has a point at the upper left end, step 4 one near the lower right end. Right: for step 3 a long arrow forward and a tiny one back, for step 4 two arrows of nearly the same length.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 1), (0, 1), (1.2, 1.3, 6.6, 5.6), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), r"$Q/K'$", "net flow : forward rate", down=0.9)
    curve(c, f, lambda q: 1 - q, 0, 1, GATE, 2, 2.0)
    q3, q4 = (math.exp(step(n) / (R * BODY)) for n in (3, 4))
    assert round(q4, 2) == 0.91 and 1 / q3 > 1400
    dot(c, f(q3, 1 - q3), DOWN, 0.13)
    dot(c, f(q4, 1 - q4), UP, 0.13)
    c.polygon([f(0.13, 0.925), f(0.32, 0.925), f(0.32, 0.99), f(0.13, 0.99)], fill="white", color=None)
    words(c, f(0.13, 0)[0], f(0, 0.955)[1], "step 3", DOWN, pos="right")
    words(c, f(0.92, 0)[0], f(0, 0.27)[1], "step 4", UP)
    for y, n, q, ink in ((4.3, 3, q3, DOWN), (1.9, 4, q4, UP)):
        words(c, 7.6, y + 1.05, f"step {n}", ink, pos="right")
        long = 3.4
        c.arrow((7.7, y + 0.45), (7.7 + long, y + 0.45), color=ink, width=2.2)
        words(c, 7.9 + long, y + 0.45, "forward", pos="right")
        if q > 0.1:
            c.arrow((7.7 + long, y), (7.7 + long * (1 - q), y), color=GREY, width=2.2)
        else:
            c.segment((7.7 + long, y - 0.1), (7.7 + long, y + 0.1), color=GREY, width=1.6)
        words(c, 7.9 + long, y, "back", GREY, pos="right")
        words(c, 7.7, y - 0.45, "net: nearly all of it" if n == 3 else "net: about a tenth", pos="right")
