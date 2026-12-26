"""A3, Chapter 5, fig:glw-check-stop. For the check question: the residuals of eight standards, with the line laid through the first four, simulated."""

import random

from _a3_05 import DISTURB, GLOW, NARROW, absorbance, ball, graph, log, page, whole, words

from chb.figlib import figure


@figure("a3-05-check-where-to-stop", size=(NARROW, 2.9), kind="graph",
        alt="A graph of the residuals of eight standards against the concentration from 0 to 5 milligrams in a litre. The "
            "first four points, up to 2, lie close to zero, on both sides of it. The points at 2.5, 3, 4 and 5 lie lower and "
            "lower under zero.")
def fig(c):
    page(c, NARROW, 2.9)
    r = random.Random(3)
    xs = [0.5, 1, 1.5, 2, 2.5, 3, 4, 5]
    ys = [100 * whole(absorbance(x)) / (log(10) * absorbance(1)) + r.gauss(0, 0.8) for x in xs]
    b1 = sum((x - 1.25) * y for x, y in zip(xs[:4], ys, strict=False)) / sum((x - 1.25) ** 2 for x in xs[:4])
    b0 = sum(ys[:4]) / 4 - 1.25 * b1
    left = [y - b0 - b1 * x for x, y in zip(xs, ys, strict=True)]
    assert max(abs(v) for v in left[:4]) < 1.6 and min(left[:4]) < 0 < max(left[:4]) and all(p > q for p, q in zip(left[4:], left[5:], strict=False)) and left[4] < -2
    f = graph(c, (1.5, 1.35, 11.6, 6.4), (0, 5.4), (-40, 10), (0, 1, 2, 3, 4, 5), (-40, -30, -20, -10, 0, 10), "quinine in the cell / (mg/L)", "residual, in units of glow")
    c.segment(f(0, 0), f(5.4, 0), color="ink", width=1.3)
    for i, (x, v) in enumerate(zip(xs, left, strict=True)):
        assert v > -40
        c.segment(f(x, 0), f(x, v), color=DISTURB, width=1.2)
        ball(c, *f(x, v), 0.12, open_=i > 3)
    words(c, 1.9, 2.4, "filled: the line was laid", "through these four", pos="right", color=GLOW)
    words(c, 11.6, 6.8, "simulated", pos="left", color="mutedtext")
