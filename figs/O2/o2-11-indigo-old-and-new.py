"""O2, Chapter 11, fig:dzn-indigo. The plant and its land in 1897, the barrels of a factory, and the one molecule of both."""

import math

import numpy as np
from _o2 import page
from _o2_11 import CENTRE, GREY, Ring, at_angle, bond, group, heading, line, say, tint

from chb.figlib import FULL, figure

H = 3.3
BLUE = "#2B3A8C"


def plant(c, x, y):
    """A stem with leaves in pairs and small flowers."""
    c.curve([(x, y), (x + 0.05, y + 1.2), (x - 0.03, y + 2.5)], color="#4C6B35", width=1.6)
    for k in range(5):
        base = np.array([x + 0.03, y + 0.55 + 0.42 * k])
        for s in (1, -1):
            d = at_angle(90 - s * (62 - 5 * k))
            for j in range(1, 4):
                q = base + 0.3 * j * d
                t = np.linspace(0, 2 * math.pi, 20)
                n = np.array([-d[1], d[0]])
                c.polygon([q + 0.17 * math.cos(a) * n * (1 if j % 2 else 1) + 0.09 * math.sin(a) * d for a in t], color="#4C6B35", width=0.5, fill="#8DB36B")
    for k in range(3):
        c.circle((x - 0.03 + 0.09 * (-1) ** k, y + 2.55 + 0.12 * k), 0.07, color=None, fill="#C96A9A")


def barrel(c, x, y):
    c.polygon([(x - 0.32, y), (x - 0.38, y + 0.45), (x - 0.32, y + 0.9), (x + 0.32, y + 0.9), (x + 0.38, y + 0.45), (x + 0.32, y)], color=BLUE, width=0.9, fill=tint(BLUE, 0.35))
    for h in (0.22, 0.68):
        c.segment((x - 0.36, y + h), (x + 0.36, y + h), color=BLUE, width=0.9)


def half(c, x, y, b, side):
    """One half of indigo. side = -1 gives the other half: the same, turned by 180 degrees around the middle of the bridge."""
    mid = np.array([x, y])
    at = lambda px, py: mid + side * np.array([px, py])
    r5 = b / (2 * math.sin(math.radians(36)))
    five = [at(*(np.array([b / 2 + r5, 0]) + r5 * at_angle(a))) for a in (180, 108, 36, -36, -108)]
    six = Ring(c, *at(b / 2 + r5 + r5 * math.cos(math.radians(36)) + b * math.cos(math.radians(30)), 0), b, ((6, 5), (1, 2), (3, 4)) if side > 0 else ((2, 3), (4, 5), (6, 1)))
    line(c, five[0], five[1], five[2])
    bond(c, five[3], five[4], first=0)
    bond(c, five[4], five[0], last=0)
    o = five[1] + side * 0.95 * b * at_angle(108)
    bond(c, five[1], o, 2, first=0)
    group(c, o, "O")
    group(c, five[4], "N")
    h = five[4] + side * 0.8 * b * at_angle(-108)
    bond(c, five[4], h)
    group(c, h, "H")
    return six, five


@figure("o2-11-indigo-old-and-new", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above on the left: a green plant and a square with sides of 84 km, the land that the plant needed in 1897. Above on the right: six blue barrels, with the words from a factory, from 1897 on. "
            "Below, in one frame: the skeleton of indigo. Two halves, each a ring of six and a ring of five atoms, are joined by a double bond. Each half has a C=O and an NH, and the C=O of one half lies next to the NH of the other.")
def blue(c):
    page(c, FULL, H)
    heading(c, 3.3, 8.05, "from fields")
    plant(c, 1.3, 4.65)
    c.polygon([(3.2, 5.05), (5.4, 5.05), (5.4, 7.25), (3.2, 7.25)], color="#4C6B35", width=1.0, fill="#DCE9CF")
    say(c, 4.3, 6.35, "7000 km$^2$")
    say(c, 4.3, 5.9, "in 1897")
    say(c, 4.3, 4.72, "84 km")
    heading(c, 10.2, 8.05, "from a factory")
    for x, y in ((9.0, 5.05), (9.8, 5.05), (10.6, 5.05), (9.4, 5.98), (10.2, 5.98), (9.8, 6.91)):
        barrel(c, x, y)
    say(c, 11.3, 6.35, "from 1897 on", pos="right")
    c.rounded_rect(0.6, 0.15, 12.85, 4.2, 0.15, color=BLUE, width=1.1, fill=tint(BLUE, 0.92))
    b = 0.68
    half(c, 4.6, 2.2, b, 1)
    half(c, 4.6, 2.2, b, -1)
    d = np.array([b / 2, 0])
    bond(c, np.array([4.6, 2.2]) - d, np.array([4.6, 2.2]) + d, 2, first=0, last=0)
    heading(c, 10.5, 2.75, "one and the same molecule", BLUE)
    say(c, 10.5, 2.2, "it takes light of 613 nm", CENTRE)
    say(c, 10.5, 1.65, "and looks blue", GREY)
