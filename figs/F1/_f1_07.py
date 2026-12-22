"""Shared by the figures of F1, Chapter 7: the colours of the chapter, the constants of the two nuclei, and a slope field.

The half-lives come from the table of radionuclides (lnhb). Each number that the text gives is checked here or in the
figure with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white. A, B and C are the three substances of a chain.
A = "#4C7391"            # the first substance, or the molybdenum; grey-blue
B = "#B3471B"            # the second, or the technetium; red-brown
C = "#0F6868"            # the third; green
FIELD = "#5B3E8C"        # the short lines of a slope field; violet

HALF_MO = 2.7479 * 24    # h, molybdenum-99 (lnhb)
HALF_TC = 6.0067         # h, technetium-99m (lnhb)
K1, K2 = math.log(2) / HALF_MO, math.log(2) / HALF_TC   # 1/h
BRANCH = 0.876           # the share of the molybdenum that becomes technetium-99m
assert (round(K1, 6), round(K2, 6), round(HALF_MO, 1)) == (0.010510, 0.115396, 65.9)


def walk(rule, y, end, n):
    """The points of a walk with n equal steps from 0 to end: the slope of each step is read at its start."""
    t, h, out = 0.0, end / n, [(0.0, y)]
    for _ in range(n):
        y += h * rule(t, y)
        t += h
        out.append((t, y))
    return out


def short_line(c, f, t, y, slope, length=0.62, **kw):
    """A line of one length on the paper, with this slope in the frame f, and its middle at (t, y)."""
    (x0, y0), (x1, y1) = f(t, y), f(t + 1, y + slope)
    dx, dy = x1 - x0, y1 - y0
    s = length / 2 / math.hypot(dx, dy)
    c.segment((x0 - s * dx, y0 - s * dy), (x0 + s * dx, y0 + s * dy), **{"color": FIELD, "width": 0.8, **kw})


def field(c, f, rule, ts, ys, **kw):
    """A slope field on a grid."""
    for t in ts:
        for y in ys:
            short_line(c, f, t, y, rule(t, y), **kw)


assert [round(walk(lambda t, y: -K2 * y, 100, 6, n)[-1][1], 1) for n in (1, 2, 6, 12, 60, 360)] == [30.8, 42.7, 47.9, 49.0, 49.8, 50.0]


def middle(t, k1, k2):
    """The share of A0 that is B at the time t, for A -> B -> C with two different constants."""
    return k1 / (k2 - k1) * (math.exp(-k1 * t) - math.exp(-k2 * t))


def top(k1, k2):
    """The time at which there is most of B."""
    return math.log(k2 / k1) / (k2 - k1)


# The pair of the text for a chain of 64 molecules, 1/min, and the technetium after a wash.
P1, P2, START = 0.10, 0.15, 64
assert round(top(P1, P2), 1) == 8.1 and round(top(K1, K2), 1) == 22.8
assert [round(START * middle(t, P1, P2), 1) for t in (5, 8, 15, 30)] == [17.2, 19.0, 15.1, 5.0]


def filled(t):
    """The technetium t hours after a wash, in percent of its highest amount after this wash."""
    return 100 * middle(t, K1, K2) / middle(top(K1, K2), K1, K2)


assert [round(filled(t), 1) for t in (3, 6, 12, 24, 48, 72)] == [36.6, 61.3, 88.3, 99.9, 83.9, 65.6]
