"""F7, Chapter 5, fig:mtx-opening. A photograph, two pictures that four numbers make of it, and an empty frame for the third set."""

import math

import numpy as np
from _f7 import page
from _f7_05 import DARK, PAPER, SHADE, matrix

from chb.figlib import FULL, figure

LYING = np.array([[0, 1], [-1, 0]])                                            # the head lies to the right on the first photograph
SETS = (np.eye(2), np.array([[0, -1], [1, 0]]), np.array([[1, 0], [0, -1]]))


def person(c, m, at, r):
    """A head with a plait on one side, on a photograph. Its own points have the head upwards, and m carries them to the page."""
    def put(pts):
        return [(at[0] + r * p[0], at[1] + r * p[1]) for p in (np.asarray(m, float) @ np.asarray(pts, float).T).T]

    def oval(x, y, a, b, start=0, end=360):
        return [(x + a * math.cos(math.radians(t)), y + b * math.sin(math.radians(t))) for t in np.linspace(start, end, 40)]

    c.path(put([(-0.95, -1.3), (0.95, -1.3), (0.95, 1.3), (-0.95, 1.3)]), closed=True, color=DARK, fill=PAPER, width=1.1)
    c.path(put([(-0.8, -1.3), (-0.74, -0.86), (-0.2, -0.62), (-0.18, -0.3), (0.18, -0.3), (0.2, -0.62), (0.74, -0.86), (0.8, -1.3)]), color=DARK, fill=SHADE, width=1.0)
    c.path(put(oval(0, 0.2, 0.46, 0.58)), closed=True, color=DARK, fill="#FBE3D0", width=1.0)
    c.path(put([*oval(0, 0.2, 0.46, 0.58, 0, 180), (-0.3, 0.42), (0.1, 0.52)]), closed=True, color=DARK, fill="#6B4A32", width=1.0)
    c.path(put([(0.4, 0.3), (0.6, 0.02), (0.55, -0.32), (0.66, -0.62), (0.74, -0.3), (0.72, 0.05), (0.46, 0.44)]), closed=True, color=DARK, fill="#6B4A32", width=0.9)
    for x in (-0.17, 0.17):
        c.circle(put([(x, 0.2)])[0], 0.05 * r, color=None, fill=DARK)
    c.path(put(oval(0, 0.0, 0.17, 0.12, 200, 340)), color=DARK, width=1.2)


@figure("f7-05-opening-four-numbers", size=(FULL, 2.3), kind="story",
        alt="Four pictures in a row. A photograph of a person whose head lies to the right, with a plait below. After the numbers 0, minus 1, 1, 0 the head is up and the plait is on the right. After the numbers 1, 0, 0, minus 1 the head still lies to the right, and the plait is above. The fourth frame is empty with a question mark, over the numbers 0.8, minus 0.6, 0.6, 0.8.")
def opening(c):
    page(c, FULL, 2.3)
    r = 1.0
    for k, m in enumerate(SETS):
        at = (1.75 + 3.35 * k, 3.75)
        person(c, m @ LYING, at, r)
        if k:
            matrix(c, (at[0], 1.15), m, cell=(0.72, 0.56))
        else:
            c.text((at[0], 1.15), "the photograph", tick=True)
    at = (1.75 + 3.35 * 3, 3.75)
    c.path([(at[0] - 1.3, at[1] - 1.3), (at[0] + 1.3, at[1] - 1.3), (at[0] + 1.3, at[1] + 1.3), (at[0] - 1.3, at[1] + 1.3)], closed=True, color="muted", width=0.9, dash="dashed")
    c.text(at, "?", size="large")
    third = np.array([[0.8, -0.6], [0.6, 0.8]])
    assert abs(math.degrees(math.atan2(third[1, 0], third[0, 0])) - 36.87) < 0.01
    matrix(c, (at[0], 1.15), third, cell=(0.86, 0.56), digits=1)
