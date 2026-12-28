"""A drawn loop with a memory: polarization against field, or magnetization against field. In units of the field that brings the loop to zero.

    branch(u, 1)     the way down (the loop was at its upper end before), zero at u = -1
    branch(u, -1)    the way up, zero at u = +1
"""

import math

SLOPE, WIDE = 0.05, 0.35                               # the small lean that every solid has, and how fast the loop turns


def branch(u, side, slope=SLOPE, wide=WIDE):
    c = 1 + wide * math.atanh(slope)
    return math.tanh((u + side * c) / wide) + slope * u


assert abs(branch(-1, 1)) < 1e-9 and abs(branch(1, -1)) < 1e-9 and branch(0, 1) > 0.95
