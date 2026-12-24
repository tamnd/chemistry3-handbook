"""O2, Chapter 11, fig:dzn-opening. A black crust, a purple alcohol and a cloth; below them the snail and the number of snails for one gram: 12,000 for 1.4 g."""

import math

import numpy as np
from _o2 import page
from _o2_11 import GREY, PURPLE, arrow, beaker, heading, say, tint

from chb.figlib import FULL, figure

H = 3.25


def snail(c, x, y, r):
    """The shell of a sea snail with spines and a long mouth."""
    edge = []
    for t in np.linspace(-0.35 * math.pi, 1.25 * math.pi, 90):
        k = r * (1 + 0.06 * math.sin(3 * t))
        wave = 0.2 * r * max(0.0, math.cos(7 * t)) ** 6
        edge.append((x + (k + wave) * math.cos(t), y + (k + wave) * math.sin(t)))
    edge += [(x - 0.35 * r, y - 1.15 * r), (x + 0.1 * r, y - 2.0 * r), (x + 0.32 * r, y - 1.95 * r)]
    c.polygon(edge, color="ink", width=1.0, fill="#E9DCC4")
    turn = np.linspace(0, 4.6 * math.pi, 160)
    c.curve([(x + 0.12 * r + 0.78 * r * math.exp(-0.17 * t) * math.cos(t - 0.6), y + 0.1 * r + 0.78 * r * math.exp(-0.17 * t) * math.sin(t - 0.6)) for t in turn], color="ink", width=0.9)
    c.curve([(x + 0.0 * r, y - 1.75 * r), (x - 0.05 * r, y - 1.2 * r), (x + 0.25 * r, y - 0.75 * r)], color="ink", width=0.8)


@figure("o2-11-opening-purple", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, with the words London, Easter 1856: a glass with a black crust on its bottom, an arrow with the word alcohol to the same glass with a purple liquid, and an arrow to a hanging cloth in purple. "
            "Below, with the words two thousand years before: a sea snail with spines, the words about 8600 snails, and an arrow to a small purple heap with the words one gram.")
def purple(c):
    page(c, FULL, H)
    heading(c, 0.3, 7.9, "London, Easter 1856", pos="right")
    beaker(c, 2.0, 4.7, 1.9, 2.3)
    c.polygon([(1.1, 4.76), (2.9, 4.76), (2.88, 5.1), (2.5, 5.0), (2.2, 5.13), (1.8, 4.98), (1.5, 5.1), (1.12, 5.02)], color=None, fill="#26262B")
    say(c, 2.0, 4.3, "a black crust")
    arrow(c, (3.6, 5.7), (5.0, 5.7), "alcohol")
    beaker(c, 6.5, 4.7, 1.9, 2.3, PURPLE, 0.62)
    say(c, 6.5, 4.3, "a purple liquid")
    arrow(c, (8.1, 5.7), (9.5, 5.7))
    c.segment((9.8, 7.15), (13.0, 7.15), color=GREY, width=1.6)
    top = [(x, 7.15) for x in (10.2, 12.6)]
    low = [(12.6 - 2.4 * k / 40, 4.95 + 0.13 * math.sin(k * math.pi / 5)) for k in range(41)]
    c.polygon(top + low, color=PURPLE, width=0.8, fill=PURPLE)
    for k in range(1, 6):
        x = 10.2 + 0.4 * k
        c.curve([(x, 7.05), (x + 0.05, 6.2), (x - 0.03, 5.2)], color=tint(PURPLE, 0.35), width=1.0)
    say(c, 11.4, 4.3, "a cloth")
    c.segment((0.3, 3.75), (13.1, 3.75), color="light", width=0.8)
    heading(c, 0.3, 3.3, "in the two thousand years before", pos="right")
    snail(c, 2.0, 1.95, 0.72)
    say(c, 3.3, 1.65, "about 8600 of them", pos="right")
    arrow(c, (7.4, 1.65), (8.8, 1.65))
    c.polygon([(9.5, 1.35), (9.8, 1.62), (10.1, 1.82), (10.35, 1.86), (10.65, 1.68), (11.1, 1.35)], color=None, fill=PURPLE)
    say(c, 11.5, 1.65, "1 gram", pos="right")
