"""The simulated readings of the home lab of P2, Chapter 10. Nobody measured them. The figure and the table use this file."""

import random

START, REST = 0.25, 0.0125          # g of shell in a cup, and the part of it that vinegar leaves
HOURS = (1, 2, 4, 8, 24)
END = 10.0                          # hours until the calcite is gone. We chose this number; the lab has to find it
STEP = 0.01                         # g, one step of the pocket scale


def left(t):
    """A flat flake keeps its area and gets thinner at a steady speed, so its mass falls along a straight line."""
    return REST + (START - REST) * max(0.0, 1 - t / END)


def readings(seed=10):
    r = random.Random(seed)
    return [max(0.0, round(left(t) + r.gauss(0, 0.006), 2)) for t in HOURS]


READ = readings()
