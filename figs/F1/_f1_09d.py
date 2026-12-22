"""Shared by the figures of F1, Chapter 9, the home lab: two pendulums of 50 cm on a string that hangs down by `sag` between two chairs.

The model has light strings and small swings across the string. The two knots are at rest in the force from the string to the chairs, the string
between them and the thread below, so the pull on each bag follows from the places of the two bags alone.
"""

import math

import numpy as np

G, THREAD, SIDE, APART = 9.81, 0.50, 0.50, 0.20        # m/s2; metres: thread, chair to knot, knot to knot


def period(length):
    return 2 * math.pi * math.sqrt(length / G)


def three_times(sag):
    """The period of both together, of both against each other, and the time of one whole exchange, in seconds."""
    a, b = period(THREAD + sag), period(THREAD + sag / (1 + 2 * SIDE / APART))
    return a, b, 1 / (1 / b - 1 / a)


def pulls(sag):
    """The matrix of the pulls, from the forces at the knots: its eigenvalues are the squares of the two frequencies."""
    mid = SIDE / (sag * APART)                         # all forces in units of the weight of one bag
    knots = np.array([[1 / sag + mid + 1 / THREAD, -mid], [-mid, 1 / sag + mid + 1 / THREAD]])
    return G / THREAD * (np.eye(2) - np.linalg.inv(knots) / THREAD)


for h in (0.05, 0.10, 0.15):
    w = np.sqrt(np.linalg.eigvalsh(pulls(h)))
    assert np.allclose(2 * math.pi / w, three_times(h)[:2])
TOGETHER, AGAINST, EXCHANGE = three_times(0.10)
assert (round(TOGETHER, 2), round(AGAINST, 2), round(EXCHANGE)) == (1.55, 1.44, 20) and round(period(THREAD), 2) == 1.42
assert (round(20 * TOGETHER, 1), round(20 * AGAINST, 1)) == (31.1, 28.8) and round(three_times(0.05)[2]) == 37
assert (round(1 / (1 / (AGAINST + 0.01) - 1 / TOGETHER)), round(1 / (1 / (AGAINST - 0.01) - 1 / TOGETHER))) == (22, 18)
