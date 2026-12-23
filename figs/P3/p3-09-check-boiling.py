"""P3, Chapter 9, fig:ice-check-boiling. The vapour lines of three invented liquids."""

import math

from _p3_09 import MATTER, STEAM, WATER, draw, graph, page, words

from chb.figlib import WIDE, figure


def line(t1, heat):
    """The vapour pressure in bar of a liquid that boils at t1 degrees at 1 bar."""
    return lambda t: math.exp(heat / 8.314 * (1 / (t1 + 273.15) - 1 / (t + 273.15)))


A, C = line(35, 27000), line(92, 40000)
B = line(75, 33000)


@figure("p3-09-check-boiling", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="Three curves of vapour pressure from 0 to 100 degrees. A reaches 1 bar at 35 degrees. B passes 0.6 bar at 60 degrees and reaches 1 bar at about 74. C reaches 1 bar last, at about 92.")
def boil(c):
    page(c, WIDE, 2.8)
    assert abs(A(35) - 1) < 1e-9 and abs(B(60) - 0.6) < 0.01, B(60)
    f = graph(c, (0, 100), (0, 1.4), (1.2, 1.15, 10.2, 6.4), (0, 20, 40, 60, 80, 100), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), "temperature in °C", "vapour pressure in bar", left=1.05,
              yticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2", "1.4"))
    for name, fn, col, dash, at in (("A", A, STEAM, "solid", (34, 1.18)), ("B", B, MATTER, "dashed", (72, 1.18)), ("C", C, WATER, "dash dot", (92, 1.18))):
        pts = [(t / 2, fn(t / 2)) for t in range(0, 201) if fn(t / 2) <= 1.4]
        draw(c, f, pts, col, 2.4, dash)
        words(c, *f(*at), name, col)
