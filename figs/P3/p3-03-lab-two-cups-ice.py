"""P3, Chapter 3, fig:tab-lab-cups. The set-up of the home lab: a bowl with ice, a cloth, and two cups on a scale."""

import numpy as np
from _p3_03 import GREY, HEAT, STOCK, WATER, note, page, rect, thermo, tint, words

from chb.figlib import FULL, figure

ICE = "#EAF4FC"


def cubes(c, places, s=0.42):
    for x, y, a in places:
        r = [(x + s * 0.7071 * np.cos(np.radians(a + 45 + 90 * k)), y + s * 0.7071 * np.sin(np.radians(a + 45 + 90 * k))) for k in range(4)]
        c.path(r, closed=True, fill=ICE, color="#6B9AC4", width=0.9)


def cup(c, x, y, w0, w1, h, fill="white"):
    c.path([(x - w1 / 2, y + h), (x - w0 / 2, y), (x + w0 / 2, y), (x + w1 / 2, y + h)], closed=fill is not None, fill=fill, color="ink", width=1.2)


@figure("p3-03-lab-two-cups-ice", size=(FULL, 2.9), aspect="auto", kind="apparatus",
        alt="Three stations. A bowl holds cold water with cubes of ice at 0 degrees. A folded cloth dries the cubes. Two paper cups, one in the other, stand on a scale with "
            "warm water, a thermometer and a spoon.")
def setup(c):
    page(c, FULL, 2.9)
    t = np.linspace(np.pi, 2 * np.pi, 40)
    bowl = [(2.1 + 1.75 * np.cos(u), 3.0 + 1.6 * np.sin(u)) for u in t]
    c.path([p for p in bowl if p[1] <= 2.75], closed=True, fill=WATER, color=None)
    cubes(c, ((1.2, 2.6, 10), (1.75, 2.75, 35), (2.3, 2.6, -12), (2.9, 2.7, 25), (1.7, 2.15, -8), (2.4, 2.05, 18)))
    c.path(bowl, color="ink", width=1.6)
    words(c, 2.1, 0.85, "ice in cold water")
    words(c, 2.1, 0.35, "0 °C inside and outside", HEAT, size="footnotesize")
    c.arrow((4.1, 2.6), (4.8, 2.6), color="ink", width=1.4)
    c.path([(5.0, 1.45), (7.6, 1.45), (7.45, 1.75), (5.2, 1.8)], closed=True, fill=tint("#B45309", 0.75), color="ink", width=0.9)
    cubes(c, ((5.8, 2.02, 4), (6.35, 2.03, -5), (6.9, 2.0, 8), (6.1, 2.48, 20)))
    c.path([(5.0, 1.8), (5.35, 2.9), (6.3, 3.15), (7.2, 2.85), (7.55, 1.8)], color=tint("#B45309", 0.2), width=1.6, dash="dashed")
    words(c, 6.3, 0.85, "dried in a cloth")
    c.arrow((7.8, 2.6), (8.5, 3.2), color="ink", width=1.4)
    # the two cups on the scale
    rect(c, 9.0, 1.3, 12.6, 1.75, tint(STOCK, 0.6), "ink", 1.0)
    rect(c, 10.2, 1.38, 11.4, 1.67, "#E5F0E0", "ink", 0.6)
    x = 10.8
    cup(c, x, 1.75, 1.75, 2.55, 3.0)
    cup(c, x, 1.97, 1.5, 2.2, 2.95, "white")
    c.path([(x - 0.74, 2.05), (x + 0.74, 2.05), (x + 0.98, 4.1), (x - 0.98, 4.1)], closed=True, fill=WATER, color=None)
    cubes(c, ((10.45, 3.95, 12), (11.0, 3.92, -10)), 0.4)
    thermo(c, x + 0.45, 2.6, 6.6, 0.62)
    c.segment((x - 0.35, 2.35), (x - 0.95, 6.3), color="ink", width=1.8)
    note(c, (x - 1.05, 3.4), (8.3, 4.5), "air between", pos="above", colour=GREY)
    words(c, x, 0.85, "200 g of water, 40 °C")
    words(c, x + 0.7, 6.4, "thermometer", GREY, pos="right", size="footnotesize")
    words(c, x - 1.1, 6.3, "spoon", GREY, pos="left", size="footnotesize")
