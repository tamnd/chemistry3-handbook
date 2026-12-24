"""P6, Chapter 3, fig:prt-several-states. One state below, five above, and their factors at kT = gap."""

from _p6_03 import FACTOR, FILL, FULL, SMALL, exp, page, rect, words

from chb.figlib import figure


@figure("p6-03-several-states-one-energy", size=(FULL, 2.7), kind="drawing",
        alt="On the left one long line for the lowest state and five short lines side by side at the height of one "
            "gap. On the right lying bars: one of the length 1 for the lower state, and five of the length 0.368 "
            "end to end, which reach 1.84.")
def f(c):
    page(c, FULL, 2.7)
    a = exp(-1)
    assert round(a, 3) == 0.368 and round(5 * a, 2) == 1.84 and round(1 + 5 * a, 2) == 2.84
    c.segment((2.35, 1.7), (3.15, 1.7), width=1.3)
    for i in range(5):
        c.segment((0.75 + 0.86 * i, 4.7), (1.4 + 0.86 * i, 4.7), width=1.3)
    c.arrow((2.75, 1.85), (2.75, 4.55), color="#BE123C", width=1.0)
    words(c, 2.95, 3.2, "gap = $kT$", pos="right", color="#BE123C")
    words(c, 2.75, 5.25, "five states")
    words(c, 2.75, 1.2, "one state")
    x0, scale = 6.4, 3.3
    y = pile_side(c, x0, 1.35, [1], scale)
    words(c, y + 0.2, 1.7, "1", pos="right", color=FACTOR)
    pile_side(c, x0, 4.35, [a] * 5, scale)
    for i in range(5):
        words(c, x0 + (i + 0.5) * a * scale, 4.7, "0.368", size=SMALL)
    words(c, x0 + 2.5 * a * scale, 5.45, "together 1.84", color=FACTOR)
    c.segment((x0, 1.0), (x0, 5.4), width=0.8)
    words(c, x0, 0.45, "factors: $q = 1 + 1.84 = 2.84$", pos="right")


def pile_side(c, x, y, values, scale, h=0.7):
    """Bars end to end from the left. Gives back the right end."""
    for i, v in enumerate(values):
        rect(c, x, y, x + v * scale, y + h, color=FACTOR, fill=FACTOR, k=0.6 + 0.2 * (i % 2), width=0.7, layer=FILL)
        x += v * scale
    return x
