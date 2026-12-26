"""B1, Chapter 7, fig:enz-warm-hot. The rate of a folded enzyme, the share that is folded, and their product. Invented for this page."""

import math

from _b1 import RIGHT, STRUT, page
from _b1_07 import GREY, graph
from chb.figlib import FULL, figure

GAS, HILL, OPEN, HALF = 8.314462618e-3, 50.0, 300.0, 328.15   # kJ/(mol K), kJ/mol, kJ/mol, K: half of it is unfolded at 55 °C


def one(t):
    """The rate of one folded enzyme at t °C, with 25 °C as 1."""
    return math.exp(HILL / GAS * (1 / 298.15 - 1 / (t + 273.15)))


def folded(t):
    return 1 / (1 + math.exp(OPEN / GAS * (1 / HALF - 1 / (t + 273.15))))


for t, value in ((30, 1.39), (40, 2.61), (50, 4.03), (60, 1.34), (70, 0.11)):
    assert round(one(t) * folded(t), 2) == value
PANELS = [("one folded enzyme", one, 15, (0, 5, 10, 15), GREY), ("share folded", folded, 1, (0, 0.5, 1), GREY),
          ("all together", lambda t: one(t) * folded(t), 5, (0, 1, 2, 3, 4, 5), RIGHT)]


@figure("b1-07-warm-then-hot", size=(FULL, 2.35), kind="graph",
        alt="Three graphs from 0 to 70 degrees Celsius. The rate of one folded enzyme rises more and more steeply, to 14 times at 70 degrees. The share of "
            "folded enzymes stays at 1 up to 45 degrees and falls to nearly 0 at 65. The product of the two rises to about 4 at 50 degrees and then falls "
            "like a cliff.")
def draw(c):
    page(c, FULL, 2.35)
    for k, (name, f, top, ticks, colour) in enumerate(PANELS):
        x = 0.85 + 4.45 * k
        at = graph(c, x, 1.25, 3.55, 3.6, (0, 70), (0, top), (0, 25, 50, 70), ticks, "°C")
        c.path([at(t, f(t)) for t in [0.5 * i for i in range(141)]], color=colour, width=2.4)
        c.text((x + 1.78, 5.4), STRUT + name, color="ink" if k < 2 else RIGHT)
        if k < 2:
            c.label((x + 3.55 + 0.23, 5.4), r"\times" if k == 0 else "=", pos="center")
