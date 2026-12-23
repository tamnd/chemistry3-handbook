"""F7, Chapter 1, fig:kal-opening. A cup, a plate and a pencil without writing, from the side and from the top."""

import math

import numpy as np
from _f7 import page
from _f7_01 import DARK, PAPER, SHADE, flat, polar

from chb.figlib import FULL, figure

FLATTER = 0.3                                            # how much a circle is pressed together when you look from the side


def oval(at, r, a=0, b=360):
    t = np.radians(np.linspace(a, b, 50))
    return [(at[0] + r * math.cos(u), at[1] + FLATTER * r * math.sin(u)) for u in t]


@figure("f7-01-opening-cup-plate-pencil", size=(FULL, 2.6), kind="drawing",
        alt="Three things on a table, each from the side and from the top. A cup with a handle, a plain round plate, and a pencil that stands upright. From the top the cup is a circle with a handle, the plate is two circles, and the pencil is a hexagon with a dot.")
def opening(c):
    page(c, FULL, 2.6)
    x, y = 2.9, 3.5
    c.path([(x + 1.0, y + 1.75), (x + 1.75, y + 1.7), (x + 1.8, y + 0.9), (x + 0.95, y + 0.55)], color=DARK, width=5.0, smooth=True)
    c.path([(x + 1.0, y + 1.75), (x + 1.75, y + 1.7), (x + 1.8, y + 0.9), (x + 0.95, y + 0.55)], color=PAPER, width=3.0, smooth=True)
    c.path([(x - 1.15, y + 2.2), *oval((x, y + 0.2), 0.95, 180, 360), (x + 1.15, y + 2.2)], closed=True, color=DARK, fill=PAPER, width=1.1)
    c.path(oval((x, y + 2.2), 1.15), closed=True, color=DARK, fill=SHADE, width=1.1)
    x = 7.1
    c.path(oval((x, y + 0.55), 1.0, 180, 360), closed=True, color=DARK, fill=SHADE, width=1.1)
    c.path(oval((x, y + 0.95), 1.75), closed=True, color=DARK, fill=PAPER, width=1.1)
    c.path(oval((x, y + 0.9), 1.1), closed=True, color=DARK, fill="white", width=0.8)
    x, r = 11.3, 0.42
    six = [(x + r * math.cos(math.radians(60 * k + 15)), 0.35 * r * math.sin(math.radians(60 * k + 15))) for k in range(6)]
    foot = sorted(k for k in range(6) if six[k][1] < 0.1)
    c.path([(px, y + 0.15 + py) for px, py in six], closed=True, color=DARK, fill=PAPER, width=1.0)
    for a, b in ((3, 4), (4, 5), (5, 0)):
        c.path([(six[a][0], y + 0.15 + six[a][1]), (six[b][0], y + 0.15 + six[b][1]), (six[b][0], y + 2.1 + six[b][1]), (six[a][0], y + 2.1 + six[a][1])],
               closed=True, color=DARK, fill=(PAPER if a != 4 else SHADE), width=1.0)
    c.path([(six[3][0], y + 2.1 + six[3][1]), (six[4][0], y + 2.1 + six[4][1]), (six[5][0], y + 2.1 + six[5][1]), (six[0][0], y + 2.1 + six[0][1]), (x, y + 2.95)],
           closed=True, color=DARK, fill="#F3E3C3", width=1.0)
    c.circle((x, y + 2.93), 0.05, fill=DARK, color=None)
    assert foot
    c.segment((1.0, 3.25), (13.2, 3.25), color="light", width=0.8)
    x, y = 2.9, 1.6
    c.path(flat([(0.9, 0.14), (1.6, 0.14), (1.6, -0.14), (0.9, -0.14)], (x, y), 1, -20), closed=True, color=DARK, fill=PAPER, width=1.0)
    for r, fill in ((1.1, PAPER), (0.92, SHADE)):
        c.circle((x, y), r, color=DARK, fill=fill, width=1.0)
    for r, fill in ((1.35, PAPER), (0.9, "white")):
        c.circle((7.1, y), r, color=DARK, fill=fill, width=1.0)
    c.path([polar(0.6, 60 * k + 15, (11.3, y)) for k in range(6)], closed=True, color=DARK, fill=PAPER, width=1.0)
    c.circle((11.3, y), 0.12, fill=DARK, color=None)
    c.text((0.05, 5.0), "side", pos="right", gap=0, color="mutedtext")
    c.text((0.05, 1.6), "top", pos="right", gap=0, color="mutedtext")
