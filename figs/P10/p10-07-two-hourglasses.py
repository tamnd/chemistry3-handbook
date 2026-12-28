"""P10, Chapter 7, section 5. Daughters for each mother in the slow and in the fast clock of uranium."""

import math

from _p10_07 import INK, curve, dot, page, plot, says, words

from chb.figlib import FULL, figure

H = 3.3
SLOW, FAST = 4468 / math.log(2), 704 / math.log(2)
VIOLET, RED = "#7C3AED", "#C2410C"


def slow(t):
    """Daughters for each mother after t thousand million years."""
    return math.exp(1000 * t / SLOW) - 1


def fast(t):
    return math.exp(1000 * t / FAST) - 1


assert abs(slow(2.614) - 0.500) < 0.001 and abs(fast(2.614) - 12.11) < 0.01


@figure("p10-07-two-hourglasses", size=(FULL, H), kind="graph",
        alt="Daughters for each mother against the age, from 0 to 4.5 thousand million years. The slow clock, on the left axis from 0 to 1, climbs almost in a straight line. The fast clock, on the right axis from 0 to 80, stays low and then climbs steeply. At 2.61 thousand million years the slow one stands at 0.50 and the fast one at 12.1.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.15, 11.6, 7.2), (0, 4.5), (0, 1.0), (0, 1, 2, 3, 4), (0, 0.5, 1.0), "age, in thousand million years", "slow clock", head=False)
    x1, y0, y1 = 11.6, 1.15, 7.2
    c.segment((x1, y0), (x1, y1), width=1.0)

    def right(t, v):
        return at(t, v / 80)

    for v in (0, 20, 40, 60, 80):
        c.segment((x1, right(0, v)[1]), (x1 + 0.08, right(0, v)[1]), width=0.8)
        words(c, x1 + 0.2, right(0, v)[1], str(v), pos="right")
    words(c, 13.35, 7.7, "fast clock", pos="left", colour="mutedtext")
    curve(c, at, slow, 0, 4.5, colour=VIOLET, width=2.0)
    curve(c, right, fast, 0, 4.45, colour=RED, width=2.0, dash="dashed")
    words(c, *at(1.45, 0.46), ["lead-206 for each", "uranium-238"], colour=VIOLET)
    words(c, *at(3.72, 0.13), ["lead-207 for each", "uranium-235"], colour=RED)
    c.segment(at(2.614, 0), at(2.614, slow(2.614)), color=INK, width=0.8, dash="dotted")
    for (x, y), what, dx, dy in ((at(2.614, slow(2.614)), "0.50", -0.1, 0.35), (right(2.614, fast(2.614)), "12.1", -0.4, 0.3)):
        dot(c, x, y, INK, 0.08)
        words(c, x + dx, y + dy, what)
    says(c, 13.35, 0.2, "model")
