"""F2, Chapter 2, fig:lbl-tree-and-fish. The environment sign, and the way from a sink to a river."""

import math

from _f2_ghs import pictogram
from _f2_label import LIQUID, STEEL, tint

from chb.figlib import FULL, figure

COLOURS = "real"
EARTH = "#9A7B4F"


def fish(c, x, y, s, flip=1):
    pts = [(x + flip * s * math.cos(t), y + 0.42 * s * math.sin(t)) for t in [math.pi * i / 12 for i in range(-10, 11)]]
    pts += [(x - flip * 1.5 * s, y + 0.42 * s), (x - flip * 1.5 * s, y - 0.42 * s)]
    c.path(pts, closed=True, fill=tint(STEEL, 0.45), color=STEEL, width=0.8)
    c.circle((x + flip * 0.6 * s, y + 0.1 * s), 0.05, fill="black", color=None)


@figure("f2-02-tree-and-fish", size=(FULL, 1.85), kind="drawing",
        alt="Left, the sign with a dead tree and a fish. Right, a sink in a house; a pipe goes from it under the ground to a river with two fish.")
def tree_and_fish(c):
    c.view(0, 13.4, 0, 4.6)
    pictogram(c, 2.3, 2.3, 2.1, "GHS09")
    c.path([(5.0, 2.0), (9.6, 2.0), (10.2, 0.15), (5.0, 0.15)], closed=True, fill=tint(EARTH, 0.72), color=None)
    c.path([(10.15, 0.15), (9.75, 1.4), (13.3, 1.4), (13.3, 0.15)], closed=True, fill=tint(LIQUID, 0.6), color=None)
    c.segment((5.0, 2.0), (9.6, 2.0), width=1.0)
    c.segment((9.75, 1.4), (13.3, 1.4), width=1.0, color=LIQUID)
    c.path([(6.3, 3.3), (6.45, 2.75), (7.35, 2.75), (7.5, 3.3)], width=1.4)
    c.segment((6.1, 3.3), (7.7, 3.3), width=1.8)
    c.path([(7.55, 3.3), (7.55, 4.0), (7.0, 4.0), (7.0, 3.8)], width=1.8, color=STEEL)
    c.path([(5.35, 2.0), (5.35, 4.45), (8.45, 4.45), (8.45, 2.0)], width=0.9, color="muted")
    c.path([(6.9, 2.75), (6.9, 1.15), (10.6, 0.75)], width=3.4, color=STEEL)
    c.arrow((8.0, 1.36), (9.4, 1.2), color="#1D4ED8", width=1.2)
    fish(c, 11.8, 0.95, 0.38)
    fish(c, 12.5, 0.45, 0.3, -1)
