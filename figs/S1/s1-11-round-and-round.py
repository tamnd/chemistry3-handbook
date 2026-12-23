"""S1, Chapter 11, fig:new-round-and-round. The way of paper as a ring. Short threads leave it, and new threads from a tree come in."""

import math
import random

from _s1 import CM, Art, ground, page
from _s1_11 import arrow, basin, news, paper_roll

from chb.figlib import FULL, figure

COLOURS = "real"


def tree(a, h=4.0, w=1.35, trunk=0.42):
    """A tree with a round crown on the line y = 0."""
    a.shape([(-0.75 * trunk, 0), (0.75 * trunk, 0), (0.45 * trunk, 0.6 * h), (-0.45 * trunk, 0.6 * h)], "#A9784C", "#6B4423", 1.3)
    m = 0.72 * h
    for k in range(9):
        t = 2 * math.pi * k / 9
        a.dot((0.68 * w * math.cos(t), m + 0.5 * w * math.sin(t)), 0.46 * w, "#5FAF62", "#2F6B38", 1.2)
    a.dot((0, m), 0.72 * w, "#5FAF62")


def threads(a, n, long, seed, w, h):
    """Loose threads, all of one length."""
    rng = random.Random(seed)
    for k in range(n):
        x, y, t = w * ((k + 0.5) / n - 0.5) + rng.uniform(-0.1, 0.1), rng.uniform(-h, h), rng.uniform(-0.9, 0.9)
        e = (0.5 * long * math.cos(t), 0.5 * long * math.sin(t))
        q = [(x - e[0], y - e[1]), (x - 0.18 * e[1], y + 0.25 * e[0]), (x + e[0], y + e[1])]
        a.stroke(q, "#7C7765", 3.4)
        a.stroke(q, "#FFFFFF", 1.9)


@figure("s1-11-round-and-round", size=(FULL, 3.3), kind="drawing",
        alt="Three arrows make a ring: from an old newspaper to a tub with mash, from the tub to a new white roll, and from the roll back to the newspaper. A tree stands "
            "outside, and an arrow brings long new threads from it into the tub. Another arrow takes short threads away from the tub.")
def round_and_round(c):
    page(c, FULL, 3.3)
    ground(c, 0.05, 0.05, 13.4, CM * 3.3 - 0.05)
    a = Art(c)
    news(Art(c, (1.55, 3.0), 1.2))
    basin(Art(c, (5.9, 4.15), 1.0), 1.55, 1.7)
    paper_roll(Art(c, (5.45, 0.55)), 1.05, 0.95)
    arrow(a, [(2.75, 5.2), (3.35, 5.62), (4.1, 5.75)])
    arrow(a, [(6.0, 3.95), (6.0, 2.95)])
    arrow(a, [(4.35, 1.45), (2.9, 1.65), (1.75, 2.7)])
    tree(Art(c, (12.1, 4.15)), 3.9, 1.1)
    threads(Art(c, (9.9, 5.25)), 5, 0.95, 3, 2.1, 0.3)
    arrow(a, [(10.7, 6.5), (9.4, 6.75), (7.95, 6.1)])
    threads(Art(c, (11.0, 1.6)), 9, 0.3, 5, 2.6, 0.5)
    arrow(a, [(7.6, 4.35), (8.4, 2.9), (9.45, 1.95)], color="#6B7480")
    a.word((9.9, 4.35), "new threads")
    a.word((11.0, 0.62), "short threads")
