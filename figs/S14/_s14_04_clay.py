"""The clay balls and toothpicks of lab:shr-clay-and-sticks."""

import numpy as np
from chb.figlib import elements

STICK, HOLE = "#C08A4B", "#3F3F46"
SIZE = {"H": 0.75, "C": 1.0, "N": 1.0, "O": 1.0}   # the radius in cm of the lab: 1.5 cm and 2 cm across
MARKS = {"H": 1, "O": 2, "N": 3, "C": 4}


def ball(c, p, s, k):
    elements.atom(c, p, s, k * SIZE[s], size="normalsize")


def hole(c, p, k):
    c.circle(p, 0.13 * k, color="white", fill=HOLE, width=0.7)


def stick(c, p, q, k):
    """A toothpick between two balls, from middle to middle. Draw it before the balls."""
    v = (np.asarray(q, float) - p) / np.hypot(*(np.asarray(q, float) - p))
    c.segment(p + 0.2 * v, q - 0.2 * v, color="ink", width=3.4)
    c.segment(p + 0.2 * v, q - 0.2 * v, color=STICK, width=2.4)


__all__ = ["MARKS", "SIZE", "ball", "hole", "stick"]
