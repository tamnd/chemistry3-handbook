"""T6, Chapter 2, fig:rfd-from-reading-to-vessel. The way of the chapter from left to right, with the error that is passed on. The numbers are those of a step of 10 percent and of the opening table."""

import math

from _t6 import GREY, REAL, mark, page, ring, says, words
from _t6_02 import ONE, TWO, card, noise, same
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-02-from-reading-to-vessel", size=(FULL, 2.7), kind="story",
        alt="Four cards in a row with arrows between them. Readings with an error of 1 percent. A rate with an error of 14 percent. "
            "A law of order one or two. A vessel of 5 or 44 cubic metres.")
def views(c):
    page(c, FULL, 2.7)
    same(noise(0.1), 0.14, 2)
    xs = [1.6, 5.0, 8.4, 11.8]
    for x, name in zip(xs, ("readings", "rate", "law", "vessel"), strict=True):
        card(c, x - 1.25, 2.3, x + 1.25, 6.0, name)
    for x, name in zip(xs[:-1], ("subtract", "compare", "compute"), strict=True):
        c.arrow((x + 1.33, 3.9), (x + 2.07, 3.9), width=1.8)
        words(c, x + 1.7, 6.35, name, colour="mutedtext")
    g = lambda x: lambda u, v: (x - 0.95 + 1.9 * u, 2.6 + 2.5 * v)
    for i, x in enumerate(xs[:3]):
        p = g(x)
        c.path([p(0, 1), p(0, 0), p(1, 0)], width=0.8, color=GREY)
    f = lambda u: 0.95 * math.exp(-1.6 * u)
    p = g(xs[0])
    for i in range(8):
        ring(c, *p(0.06 + 0.125 * i, f(0.06 + 0.125 * i)), r=0.08)
    p = g(xs[1])
    c.path([p(i / 30, f(i / 30)) for i in range(31)], width=1.6, color=REAL)
    c.segment(p(0.1, f(0.4) + 0.3 * 1.6 * f(0.4)), p(0.75, f(0.4) - 0.35 * 1.6 * f(0.4)), width=1.3)
    mark(c, *p(0.4, f(0.4)))
    p = g(xs[2])
    c.path([p(0, 0), p(0.95, 0.9)], width=1.6, color=ONE, dash="dashed")
    c.path([p(i / 30, 0.9 * (i / 30 / 0.95) ** 2) for i in range(29)], width=1.6, color=TWO)
    tank(c, xs[3], 2.75, w=1.5, h=1.45, reach=0.3, arrows=False)
    for x, t in zip(xs, ("1 percent", "14 percent", "order 1 or 2", "5 or 44"), strict=True):
        words(c, x, 1.75, t)
    words(c, xs[3], 1.32, "cubic metres")
    words(c, 0.35, 0.95, "the doubt at each place", pos="right", colour="mutedtext", gap=0)
    says(c, 13.2, 0.35, "computed for a step of 10 percent and for the opening table")
