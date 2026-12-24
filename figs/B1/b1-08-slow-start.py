"""B1, Chapter 8, fig:mmk-slow-start. The first three milliseconds of the scheme: the pockets fill, then the product grows."""

import math

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import line, plain, say
from chb.figlib import FULL, figure

K1, K_1, KCAT, S = 1e7, 990.0, 10.0, 1e-4                 # L/(mol s), 1/s, 1/s, mol/L; invented
TAU = 1000 / (K1 * S + K_1 + KCAT)                        # ms
TOP = K1 * S * TAU / 1000                                 # the share of full pockets later


def full(t):
    return TOP * (1 - math.exp(-t / TAU))


def product(t):
    """Molecules of product for 1000 enzymes after t ms."""
    return KCAT * TOP * (t - TAU * (1 - math.exp(-t / TAU)))


@figure("b1-08-slow-start", size=(FULL, 2.8), kind="graph",
        alt="Two graphs over the first three milliseconds. Left, the share of full pockets rises quickly and is flat at 50 percent after two milliseconds. Right, the product begins flat and then grows along a straight "
            "line; the line followed back meets the axis at 0.5 milliseconds.")
def draw(c):
    page(c, FULL, 2.8)
    assert abs(TAU - 0.5) < 1e-9 and abs(TOP - 0.5) < 1e-9
    n, e, p, dt = 0.0, 0.0, 0.0, 1e-4                      # by small steps, as a second way
    while n < 3 - 1e-9:
        e, p, n = e + dt / 1000 * (K1 * S * (1 - e) - (K_1 + KCAT) * e), p + dt / 1000 * KCAT * e * 1000, n + dt
    assert abs(e - full(3)) < 1e-3 and abs(p - product(3)) < 0.02
    left = graph(c, 1.35, 1.35, 4.8, 4.75, (0, 3), (0, 60), (0, 1, 2, 3), (0, 25, 50), "time in ms", "full pockets, in percent", fx=plain, fy=plain)
    right = graph(c, 8.05, 1.35, 4.8, 4.75, (0, 3), (0, 15), (0, 1, 2, 3), (0, 5, 10, 15), "time in ms", "product, for 1000 enzymes", fx=plain, fy=plain)
    line(c, left, lambda t: 100 * full(t), 0, 3, PROTEIN, 2.2)
    line(c, right, product, 0, 3, PROTEIN, 2.2)
    c.segment(right(TAU, 0), right(3, KCAT * TOP * (3 - TAU)), width=1.0, dash="dashed")
    c.segment((right(TAU, 0)[0], right(0, 0)[1] - 0.09), (right(TAU, 0)[0], right(0, 0)[1] + 0.09), width=1.4)
    c.text(right(TAU, 0), r"$\tau$", pos="below", gap=4)
    say(c, right(1.62, 3.6), "5 more in 1 ms", colour="mutedtext", gap=2)
