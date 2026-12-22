"""F2, Chapter 5, fig:mak-acid-into-water. Where the heat goes: a drop of acid in much water, and a drop of water on much acid. A drawing of the reason."""

import math
import random

from _f2_05 import GOOD, PALE, PUSH, WATER, tint

from chb.figlib import FULL, figure

ACID = "#8A7A4A"
W, H, LEVEL = 6.6, 8.2, 5.4


def beaker(c, fill, line):
    c.path([(-W / 2, 0), (W / 2, 0), (W / 2, LEVEL), (-W / 2, LEVEL)], closed=True, color=None, fill=fill)
    c.segment((-W / 2, LEVEL), (W / 2, LEVEL), color=line, width=0.9)


def wall(c):
    c.path([(-W / 2 - 0.25, H), (-W / 2, H - 0.3), (-W / 2, 0), (W / 2, 0), (W / 2, H)], width=1.1)


@figure("f2-05-acid-into-water", size=(FULL, 2.9), panels=2, kind="drawing",
        alt="Two beakers. On the left a drop of acid sinks through much water, and a faint warmth spreads in all of the water. On the right a drop of water lies on top of much acid, "
            "the spot is hot, and drops of acid fly out of the beaker. The left one has a tick and the right one a cross.")
def acid(a, b):
    for c, cap in ((a, "acid into water"), (b, "water into acid: never")):
        c.view(-7.6, 7.6, -0.6, 13.2)
        c.caption = cap
    beaker(a, PALE, WATER)
    for i, (r, t) in enumerate(((2.5, 0.88), (1.9, 0.80), (1.3, 0.72), (0.7, 0.62))):     # the heat thins out in the water
        a.path([(r * math.cos(u), 2.55 + 0.95 * r * math.sin(u)) for u in [2 * math.pi * k / 40 for k in range(40)]], closed=True, color=None, fill=tint(PUSH, t))
    a.path([(0, LEVEL), (0.15, 4.4), (-0.12, 3.6), (0.05, 2.9)], color=ACID, width=1.8, smooth=True)
    a.circle((0, 2.5), 0.3, fill=ACID, color="ink", width=0.5)
    a.circle((0, 9.4), 0.33, fill=ACID, color="ink", width=0.5)
    a.path([(0, 8.8), (0, 6.2)], color="muted", width=1.0, arrow="->")
    a.text((0.6, 9.4), "a drop of acid", pos="right", gap=1)
    a.text((3.6, 2.7), "much water", pos="right", gap=1)
    a.text((3.6, 1.7), "takes the heat", pos="right", gap=1, color=GOOD)
    wall(a)
    a.path([(-6.4, 5.2), (-5.9, 4.5), (-4.9, 6.4)], color=GOOD, width=2.0)
    beaker(b, tint(ACID, 0.6), ACID)
    for r, t in ((1.5, 0.7), (1.1, 0.45), (0.75, 0.15)):
        b.path([(1.25 * r * math.cos(u), LEVEL + 0.55 * r * math.sin(u)) for u in [math.pi + math.pi * k / 20 for k in range(21)]], closed=True, color=None, fill=tint(PUSH, t))
    b.path([(0.85 * math.cos(u), LEVEL + 0.42 * math.sin(u)) for u in [math.pi * k / 20 for k in range(21)]], closed=True, fill=tint(WATER, 0.6), color=WATER, width=0.8)
    rng = random.Random(3)
    for k in range(9):
        u = math.radians(35 + 110 * k / 8)
        d = rng.uniform(3.0, 5.6)
        q = (d * math.cos(u), LEVEL + 0.4 + d * math.sin(u))
        b.segment((0.45 * q[0], LEVEL + 0.4 + 0.45 * (q[1] - LEVEL - 0.4)), (0.86 * q[0], LEVEL + 0.4 + 0.86 * (q[1] - LEVEL - 0.4)), color=tint(PUSH, 0.4), width=0.8)
        b.circle(q, 0.2, fill=ACID, color="ink", width=0.4)
    wall(b)
    b.text((-3.7, 5.9), "one drop", pos="left", gap=1)
    b.text((-3.7, 4.9), "takes the heat", pos="left", gap=1, color=PUSH)
    b.text((3.6, 2.7), "much acid", pos="right", gap=1)
    for e in (1, -1):
        b.segment((-6.6, 1.9 - 0.8 * e), (-5.0, 1.9 + 0.8 * e), color=PUSH, width=2.0)
