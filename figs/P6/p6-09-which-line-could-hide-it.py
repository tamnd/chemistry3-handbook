"""P6, Chapter 9, fig:lef-which-line. How wrong each measured number must be, if it alone closes the gap."""

from _p6_09 import (
    FULL,
    GAP,
    HEATS,
    LINES,
    MANY,
    SMALL,
    R,
    exp,
    grid,
    hatch,
    page,
    rect,
    words,
)
from chb.figlib import figure

NEEDS = [100 * GAP / v for v in LINES[:4]] + [100 * (exp(GAP / R) - 1)]
assert [f"{v:.1f}" for v in NEEDS] == ["8.6", "14.9", "49.6", "2.2", "48.2"], NEEDS
assert f"{3.170 * exp(GAP / R):.2f}" == "4.70"


@figure("p6-09-which-line-could-hide-it", size=(FULL, 2.35), kind="graph",
        alt="Five bars, percent by which a measured number must be off to close the gap. Heat capacities of ice 8.6, heat of melting "
            "14.9, heat capacity of water 49.6, heat of evaporation 2.2, pressure of the steam 48.2. The bar with 2.2 is marked.")
def f(c):
    page(c, FULL, 2.35)
    x0, k = 5.6, 0.125
    grid(c, [x0 + k * v for v in (0, 10, 20, 30, 40, 50)], 1.15, 5.75)
    for v in (0, 10, 20, 30, 40, 50):
        words(c, x0 + k * v, 0.85, str(v), size=SMALL)
    words(c, x0 + 25 * k, 0.35, "this number must be off by so many percent", size=SMALL)
    names = ("the heat capacities of ice", "the heat of melting", "the heat capacity of water", "the heat that makes steam",
             "the pressure of the steam")
    for i, (s, v) in enumerate(zip(names, NEEDS)):
        y = 5.3 - 0.92 * i
        low = i == 3
        rect(c, x0, y - 0.24, x0 + k * v, y + 0.24, color=MANY if low else HEATS, fill=MANY if low else HEATS, k=0.45 if low else 0.7, width=0.8)
        if low:
            hatch(c, x0, y - 0.24, x0 + k * v, y + 0.24)
        words(c, x0 - 0.25, y, s, pos="left", color=MANY if low else "ink")
        words(c, x0 + k * v + 0.15, y, f"{v:.1f}" + r"\,\%", pos="right", color=MANY if low else HEATS)
    words(c, x0 + k * NEEDS[3] + 1.4, 5.3 - 0.92 * 3, "the only suspect", pos="right", size=SMALL, color=MANY)
