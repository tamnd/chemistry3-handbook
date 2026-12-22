"""F1, Chapter 10, fig:wav-slope-is-turned. The tip of a turning arrow moves at a right angle to the arrow."""

import math

import numpy as np

from _f1_10 import FIRST, HEAVY, SECOND

from chb.figlib import WIDE, figure

A, D = 0.62, 0.22


def at(a, r=1.0):
    return 4.0 * r * np.array([math.cos(a), math.sin(a)])


@figure("f1-10-slope-is-turned", size=(WIDE, 2.7), kind="drawing",
        alt="A part of a circle with the radius 1. An arrow z points from the centre to the circle at the angle theta, and a second, dashed arrow "
            "points there after a small further turn. From the first tip a short arrow goes to the second tip, at a right angle to z, "
            "marked i z times delta theta.")
def slope_is_turned(c):
    c.path([at(a) for a in np.linspace(-0.12, 1.45, 80)], color="muted", width=0.8)
    c.path([(-0.3, 0), (4.9, 0)], width=0.6, arrow="->")
    c.path([(0, -0.3), (0, 4.3)], width=0.6, arrow="->")
    c.arrow((0, 0), at(A), color=FIRST, width=HEAVY)
    c.arrow((0, 0), at(A + D), color=FIRST, width=1.1, dash="dashed")
    side = np.array([-math.sin(A), math.cos(A)])
    c.arrow(at(A), at(A) + 4.0 * D * side, color=SECOND, width=HEAVY + 0.3)
    c.right_angle(tuple(at(A)), (0, 0), tuple(at(A) + side))
    c.path([at(a, 0.28) for a in np.linspace(0.03, A - 0.04, 20)], width=0.7, arrow="->")
    c.text(at(A / 2, 0.3), "θ", pos="right", gap=3)
    c.path([at(a, 0.62) for a in np.linspace(A, A + D, 12)], width=0.7)
    c.text(at(A + D * 0.62, 0.64), "Δθ", pos="above right", gap=1)
    c.label(at(A, 0.5), "z", pos="below right", gap=3, color=FIRST)
    c.text(at(A) + 2.2 * D * side, "iz Δθ, as long as Δθ", pos="right", gap=5, color=SECOND)
    c.text((4.0, 0), "1", pos="below right", gap=3)
    c.view(-0.5, 7.0, -0.5, 4.4)
