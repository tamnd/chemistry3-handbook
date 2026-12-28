"""P10, Chapter 7, section 5. Both ratios of a crystal in one figure, and the loss of lead."""

import math

from _p10_07 import CURVE, GREY, INK, curve, dot, page, plot, ring, says, words

from chb.figlib import FULL, figure

H = 3.5
SLOW, FAST = 4468 / math.log(2), 704 / math.log(2)


def place(t):
    """The two ratios of a crystal that lost nothing, after t thousand million years: the fast clock, then the slow one."""
    return math.exp(1000 * t / FAST) - 1, math.exp(1000 * t / SLOW) - 1


OLD = 2.614
assert abs(place(OLD)[0] - 12.11) < 0.01


@figure("p10-07-line-of-agreement", size=(FULL, H), kind="graph",
        alt="A curve through the points of equal ages, from the corner at zero to 3 thousand million years, with marks at 0.5, 1, 1.5, 2, 2.5 and 3. An open point on it at 2.61 slides along a straight dashed line toward the corner when a third of the lead is lost, and a second open point lies there below the curve.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.15, 12.8, 7.8), (0, 18), (0, 0.6), (0, 3, 6, 9, 12, 15, 18), (0, 0.2, 0.4, 0.6), "lead-207 for each uranium-235", "lead-206 for each uranium-238", grid=True)
    curve(c, lambda t, _: at(*place(t)), lambda t: t, 0, 2.95, colour=CURVE, width=2.0)
    for t in (0.5, 1.0, 1.5, 2.0, 2.5):
        x, y = at(*place(t))
        dot(c, x, y, CURVE, 0.06)
        words(c, x - 0.3, y + 0.33, f"{t:.1f}", colour=CURVE)
    u, v = place(OLD)
    c.segment(at(0, 0), at(u, v), color=GREY, width=1.0, dash="dashed")
    c.arrow(at(0.97 * u, 0.97 * v), at(0.70 * u, 0.70 * v), color=INK, width=1.4)
    ring(c, *at(u, v), INK)
    ring(c, *at(2 * u / 3, 2 * v / 3), INK)
    words(c, *at(u + 0.5, v - 0.035), "2.61, nothing lost", pos="right")
    words(c, *at(2 * u / 3 + 0.5, 2 * v / 3 - 0.035), "a third of the lead is gone", pos="right")
    words(c, *at(3.5, 0.52), ["age, in thousand", "million years"], colour=CURVE)
    says(c, 13.35, 0.2, "model")
