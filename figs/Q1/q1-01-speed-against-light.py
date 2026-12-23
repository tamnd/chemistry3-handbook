"""Q1, Chapter 1, fig:col-speed. The speed at the lowest place as a part of the speed of light, against the charge."""

from _q1 import GREY, MINUS, PLUS, page
from _q1_01 import ALPHA, graph

from chb.figlib import WIDE, figure

ATOMS = ((1, "H"), (18, "Ar"), (26, "Fe"), (47, "Ag"), (79, "Au"))
assert round(100 * 18 * ALPHA) == 13 and round(100 * 79 * ALPHA) == 58 and 100 * ALPHA < 1


@figure("q1-01-speed-against-light", size=(WIDE, 2.7), kind="graph", aspect="auto",
        alt="A straight line from zero. At the charge 1 the speed is below one percent of that of light, at argon 13 percent, at iron 19, "
            "at silver 34 and at gold 58. Above one half the line is dashed.")
def speed(c):
    page(c, WIDE, 2.7)
    f = graph(c, (0, 100), (0, 80), (1.2, 1.25, 10.2, 5.9), (0, 20, 40, 60, 80, 100), (0, 20, 40, 60, 80), "charge of the nucleus $Z$", "speed in percent of the speed of light")
    half = 0.5 / ALPHA
    c.segment(f(0, 0), f(half, 50), color=PLUS, width=1.9)
    c.segment(f(half, 50), f(100, 10000 * ALPHA), color=MINUS, width=1.6, dash="dashed")
    c.segment(f(0, 50), f(100, 50), color=GREY, width=0.8, dash="dotted")
    for z, name in ATOMS:
        q = f(z, 100 * z * ALPHA)
        c.points([q], color="ink", r=2.6)
        c.text(q, name, pos="above right" if z == 1 else "below right", gap=11 if z == 1 else 4)
    c.text(f(4, 50), "do not trust the line above here", pos="above right", gap=3, size="footnotesize", color=MINUS)
