"""F2, Chapter 1, fig:rsk-lab-two-lists. Two lists for one kitchen: 5 things on one, 3 on the other, 6 on both, and some on neither."""

import math

from _f2_01 import CALM, HOT, WATER, tint, words

from chb.figlib import FULL, figure

MINE = [(2.6, 3.35), (2.1, 2.5), (3.1, 2.5), (2.4, 1.6), (3.4, 1.35)]
BOTH = [(5.4, 3.35), (6.3, 3.0), (5.3, 2.45), (6.3, 2.1), (5.3, 1.6), (6.1, 1.3)]
OTHER = [(8.2, 3.15), (8.7, 2.3), (8.0, 1.6)]
NOBODY = [(0.75, 0.6), (9.7, 4.1), (9.85, 0.75)]
A, B = (4.35, 2.4, 2.95, 1.85), (7.05, 2.4, 2.45, 1.75)     # middle, half width and half height of the two ovals


def ring(cx, cy, a, b):
    return [(cx + a * math.cos(t), cy + b * math.sin(t)) for t in [i * math.pi / 60 for i in range(120)]]


def inside(p, q):
    return ((p[0] - q[0]) / q[2]) ** 2 + ((p[1] - q[1]) / q[3]) ** 2 <= 1


@figure("f2-01-lab-two-lists", size=(FULL, 2.05), kind="drawing",
        alt="Two ovals that overlap. The left one is your list with 11 things, the right one is the list of the other person with 9 things. Six dots lie in "
            "both, five only in yours, three only in the other. Outside of both ovals are three empty rings, one of them broken: the two or three things "
            "that nobody has seen.")
def two_lists(c):
    c.view(0, 13.4, 0, 5.18)
    c.path(ring(*A), closed=True, fill=tint(WATER, 0.88), color=None)
    c.path(ring(*B), closed=True, fill=tint(CALM, 0.88), color=None)
    both = [p for p in ring(*A) if inside(p, B)] + [p for p in ring(*B) if inside(p, A)]
    both.sort(key=lambda p: math.atan2(p[1] - 2.4, p[0] - 5.95))
    c.path(both, closed=True, fill=tint(CALM, 0.65), color=None)
    c.path(ring(*A), closed=True, color=WATER, width=1.4)
    c.path(ring(*B), closed=True, color=CALM, width=1.4)
    for p in MINE + BOTH + OTHER:
        c.circle(p, 0.16, fill="ink", color=None)
    for k, p in enumerate(NOBODY):
        c.path(ring(*p, 0.18, 0.18), closed=True, fill="white", color=HOT, width=1.3, **({"dash": "dashed"} if k == 2 else {}))
    words(c, 3.1, 4.75, r"your list: $n_1 = 11$", size="small", color=WATER)
    words(c, 7.6, 4.75, r"the other list: $n_2 = 9$", size="small", color=CALM)
    words(c, 11.75, 3.6, ["on both: $b = 6$", "on paper: 14", "in all: about 16.5"], size="small", step=0.5)
    words(c, 11.75, 1.2, ["seen by nobody:", "2 or 3"], size="small", color=HOT, step=0.45)
