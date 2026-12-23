"""Q1, Chapter 1, fig:col-check-double. The price of a room and three other curves. The price of the double room is C."""

import math

from _q1 import MINUS, PLUS, POTENTIAL, page
from _q1_01 import graph, price

from chb.figlib import WIDE, figure

CURVES = (("A", PLUS, 2.0), ("B", MINUS, 0.5), ("C", POTENTIAL, 0.25))
assert abs(price(2 * 60) - 0.25 * price(60)) < 1e-12


@figure("q1-01-check-double-the-room", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="Four curves that fall with the size r of the room, from 0 to 200 picometres. The black one is the price. Curve A lies at "
            "twice its height, curve B at half of it and curve C at a quarter of it.")
def double(c):
    page(c, WIDE, 2.6)
    f = graph(c, (0, 200), (0, 40), (1.0, 1.25, 10.0, 5.6), (0, 50, 100, 150, 200), (0, 10, 20, 30, 40), "$r$ in pm", "energy in eV")
    f.curve(price, math.sqrt(price(1) / 40), 200, color="ink", width=2.0)
    for (name, colour, k), at in zip(CURVES, (34, 23, 12), strict=True):
        f.curve(lambda r, k=k: k * price(r), math.sqrt(k * price(1) / 40), 200, color=colour, width=1.4, dash="dashed")
        q = f(math.sqrt(k * price(1) / at), at)
        c.circle(q, 0.24, color=colour, width=1.0, fill="white")
        c.text(q, name, pos="center", color=colour)
