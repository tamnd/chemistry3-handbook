"""A1, Chapter 5, fig:abt-check-stir. The pH in two open flasks against the time, a drawing and not a measurement."""

import math

from _a1_05 import ANALYTE, STRUT, TITRANT, draw, graph, page

from chb.figlib import FULL, figure


def a(t):
    return 6.2 if t < 2 else 7.4 + 1.9 * math.exp(-(t - 2) / 2.6)


def b(t):
    return 6.2 if t < 2 else 7.6 - 0.95 * math.exp(-(t - 2) / 2.6)


@figure("a1-05-check-stir-or-wait", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Two drawn curves of the pH against the time. In flask A the pH jumps up at the arrow and then comes slowly back, but not all the way. In flask B it jumps up a little at the arrow and then climbs on slowly.")
def wait(c):
    page(c, FULL, 2.35)
    for x0, name, g in ((0.6, "flask A", a), (7.3, "flask B", b)):
        f = graph(c, (0, 10), (5.5, 10), (x0, 0.85, x0 + 5.7, 4.75), [], [], x="time", y="pH", grid=False, below=0.4)
        pts = [(t / 100, g(t / 100)) for t in range(0, 951)]
        draw(c, f, pts, ANALYTE, 2.4)
        c.arrow(f(2, 5.55), f(2, 6.1), color=TITRANT, width=1.3)
        c.text(f(2.2, 5.8), STRUT + "base goes in", pos="right", color=TITRANT)
        c.text((x0 + 3.2, 5.15), STRUT + name)
