"""T2, Chapter 9, fig:dst-hill-and-valley. Three lenses of invented pairs, from one simple model of two liquids."""

import math

from _t2 import says
from _t2_09 import FULL, LIQUID, VAPOUR, dot, graph, page, words

from chb.figlib import figure

A, B = 80.0, 90.0                                                   # the invented boiling points in °C


def boil(x, push):
    """The boiling point at 1 bar of a liquid with the share x of A, and its vapour. ln gamma = push * (share of the other)^2, and
    each pure liquid follows Trouton's rule: ln p = 10.6 (1 - Tb/T)."""
    pure = lambda t, b: math.exp(10.6 * (1 - (b + 273.15) / (t + 273.15)))                        # noqa: E731
    lo, hi = 0.0, 200.0
    for _ in range(60):
        t = (lo + hi) / 2
        p = x * math.exp(push * (1 - x) ** 2) * pure(t, A) + (1 - x) * math.exp(push * x * x) * pure(t, B)
        lo, hi = (t, hi) if p < 1 else (lo, t)
    return lo, x * math.exp(push * (1 - x) ** 2) * pure(lo, A)


@figure("t2-09-hill-and-valley", size=(FULL, 2.9), kind="phase-map",
        alt="Three graphs of the boiling point against the share of A. The first is a lens between 90 and 80 degrees. In the second both lines "
            "touch at a lowest point below 80 degrees. In the third both lines touch at a highest point above 90 degrees.")
def views(c):
    page(c, FULL, 2.9)
    for k, (push, name) in enumerate(((0.0, "alike"), (0.9, "push each other away"), (-0.9, "hold each other"))):
        x = 1.05 + 4.3 * k
        g = graph(c, (x, 1.35, x + 3.4, 5.75), (0, 1), (70, 100), [0, 0.5, 1], [70, 80, 90, 100], "share of A", "°C")
        xs = [i / 80 for i in range(81)]
        run = [boil(v, push) for v in xs]
        c.path([g(v, t) for v, (t, _) in zip(xs, run, strict=True)], color=LIQUID, width=1.7)
        c.path([g(y, t) for t, y in run], color=VAPOUR, width=1.7)
        words(c, x + 1.7, 6.85, name)
        if push:
            t, y, v = min((abs(y - v), t, v) for v, (t, y) in zip(xs[1:-1], run[1:-1], strict=True))
            assert t < 0.01 and (y < A if push > 0 else y > B)
            dot(c, g(v, y))
            words(c, *g(v, y + (-2.6 if push > 0 else 2.6)), "azeotrope")
    words(c, 3.55, 4.9, "vapour", pos="center", colour=VAPOUR)
    words(c, 1.95, 2.75, "liquid", pos="center", colour=LIQUID)
    says(c, 13.2, 0.3, "computed for invented pairs")
