"""P3, Chapter 9, fig:ice-check-freedom. The map of an invented substance with four marked places."""

import math

from _p3_09 import draw, graph, page, words

from chb.figlib import WIDE, figure

T3, L3 = 260, -0.6


def lower(T): return L3 + 2700 * (1 / T3 - 1 / T)
def upper(T): return L3 + 1700 * (1 / T3 - 1 / T)


@figure("p3-09-check-freedom", size=(WIDE, 3.0), aspect="auto", kind="phase-map",
        alt="A map with three lines that meet at C. The melting line goes up from C and leans to the right. A stands in the field at the left, B on the melting line, C at the corner, and D at the left at a pressure lower than that of the corner.")
def places(c):
    page(c, WIDE, 3.0)
    f = graph(c, (200, 400), (-2.6, 2), (1.3, 1.15, 10.3, 6.85), (200, 250, 300, 350, 400), (-2, -1, 0, 1, 2), "temperature in K", "pressure in bar", left=1.15, yticklabels=("0.01", "0.1", "1", "10", "100"))
    draw(c, f, [(T, lower(T)) for T in range(200, 261) if lower(T) > -2.6], "ink", 2.4)
    draw(c, f, [(T, upper(T)) for T in range(260, 401, 2)], "ink", 2.4)
    draw(c, f, [(T3, L3), (T3 + 12, 2)], "ink", 2.4)
    for name, T, y, dx, dy in (("A", 225, 0.9, 0.35, 0), ("B", T3 + 12 * (1.2 - L3) / (2 - L3), 1.2, 0.4, 0), ("C", T3, L3, 0.1, -0.42), ("D", 222, -1.25, -0.35, 0.05)):
        p = f(T, y)
        c.circle(tuple(p), 0.13, n=24, fill="#BE123C", color="white", width=0.8)
        words(c, p[0] + dx, p[1] + dy, name, "#BE123C", size="normalsize")
    assert -1.25 > lower(222) and math.isfinite(lower(222))
