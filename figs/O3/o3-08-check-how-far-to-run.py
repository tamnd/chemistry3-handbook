"""O3, Chapter 8, fig:kie-check-how-far. The error of an effect against the part that has reacted, for 0.3 percent on each area."""

import math

from _o3_08 import curve, dot, figure, graph, page
W, H = 4.5, 2.6


def error(p):
    """Two areas before and two in the rest, each with 0.3 percent, make 0.6 percent on the ratio."""
    return 0.3 * 2 / math.log(1 / (1 - p / 100))


@figure("o3-08-check-how-far-to-run", size=(W, H), aspect="auto", kind="graph",
        alt="A falling curve. The error of the effect is 1.2 percent when 40 percent have reacted, 0.87 at 50, 0.26 at 90 and 0.15 at 98.")
def how_far(c):
    page(c, W, H)
    f = graph(c, (1.0, 1.1, 10.9, 5.7), (30, 100), (0, 1.8), "part that has reacted, in percent", "error of the effect, in percent", [30, 40, 50, 60, 70, 80, 90, 100],
              [0, 0.5, 1.0, 1.5], yd=1)
    curve(c, f, error, 31, 99.5)
    for p in (50, 90, 98):
        dot(c, f, p, error(p), f"${error(p):.2f}$", "above right" if p == 50 else "above", "accent")
