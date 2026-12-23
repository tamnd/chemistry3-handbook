"""P3, Chapter 12, fig:ext-check-two-reactions. A made-up map with four points."""

import math

from _p3_12 import GIBBS, dot, page, ph, words

from chb.figlib import WIDE, figure

COLOURS = "real"
TILT = 0.9
MIDDLE = (5.0, 3.0)


def g(x, y):
    u, v = x - MIDDLE[0], y - MIDDLE[1]
    return u * u / 2.6 + v * v + TILT * u * v / 1.7


def slopes(x, y):
    u, v = x - MIDDLE[0], y - MIDDLE[1]
    return 2 * u / 2.6 + TILT * v / 1.7, 2 * v + TILT * u / 1.7


def ray(level, t):
    q = g(MIDDLE[0] + math.cos(t), MIDDLE[1] + math.sin(t))
    r = math.sqrt(level / q)
    return MIDDLE[0] + r * math.cos(t), MIDDLE[1] + r * math.sin(t)


V = 1.45
B = (MIDDLE[0] - V * TILT / 1.7 * 2.6 / 2, MIDDLE[1] + V)              # the first slope is zero
U = 2.3 * math.sqrt(g(*B) / g(MIDDLE[0] + 2.3, MIDDLE[1] - TILT * 2.3 / 1.7 / 2))
C = (MIDDLE[0] + U, MIDDLE[1] - TILT * U / 1.7 / 2)                   # the second slope is zero
A = (2.55, 2.1)
assert abs(slopes(*B)[0]) < 1e-9 and abs(slopes(*C)[1]) < 1e-9 and min(abs(s) for s in slopes(*A)) > 0.5


@figure("p3-12-check-two-reactions", size=(WIDE, 2.5), kind="graph",
        alt="Closed lines of equal height around a lowest point D. Point A lies on the left where a line runs at a slant. Point B lies above, "
            "at the top of its line, where the line runs level. Point C lies at the right end of its line, where the line runs straight up.")
def two_reactions(c):
    page(c, WIDE, 2.5)
    f = ph.Frame(c, (0, 10), (0, 6), box=(0.9, 0.8, 9.6, 5.8))
    c.arrow(f(0, 0), f(10.2, 0), width=0.9)
    c.arrow(f(0, 0), f(0, 6.2), width=0.9)
    c.text(f(10.2, 0), "$\\xi_1$", pos="right", gap=3)
    c.text(f(0, 6.2), "$\\xi_2$", pos="right", gap=4)
    for level in (0.12, 0.7, g(*B), g(*A)):
        c.path([f(*ray(level, 2 * math.pi * k / 180)) for k in range(181)], color=GIBBS, width=0.9)
    for p, name, pos in ((A, "A", "below left"), (B, "B", "above"), (C, "C", "right"), (MIDDLE, "D", "above right")):
        dot(c, f(*p), r=0.1)
        words(c, f(*p), name, pos=pos, gap=4)
