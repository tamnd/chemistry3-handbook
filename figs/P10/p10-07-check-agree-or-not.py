"""P10, Chapter 7, section 5. Four crystals and the line of agreement, for a check."""

import math

from _p10_07 import CURVE, INK, curve, dot, page, plot, ring, says, words

from chb.figlib import FULL, figure

H = 3.2
SLOW, FAST = 4468 / math.log(2), 704 / math.log(2)
CRYSTALS = {"W": (6.165, 0.364), "X": (1.677, 0.168), "Y": (4.316, 0.255), "Z": (6.165, 0.500)}


def place(t):
    return math.exp(1000 * t / FAST) - 1, math.exp(1000 * t / SLOW) - 1


for _k, _t in (("W", 2.0), ("X", 1.0)):
    assert all(abs(a - b) < 0.002 for a, b in zip(CRYSTALS[_k], place(_t), strict=True)), (_k, place(_t))
assert all(abs(a / b - 0.7) < 0.001 for a, b in zip(CRYSTALS["Y"], CRYSTALS["W"], strict=True))


@figure("p10-07-check-agree-or-not", size=(FULL, H), kind="graph",
        alt="The line of agreement with marks at 0.5, 1.0, 1.5, 2.0 and 2.5 thousand million years, and four crystals. X lies on it at 1.0 and W at 2.0. Y lies below it, on the straight line from the corner to W. Z lies well above it, straight over W.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.15, 12.8, 7.1), (0, 12), (0, 0.6), (0, 2, 4, 6, 8, 10, 12), (0, 0.2, 0.4, 0.6), "lead-207 for each uranium-235", "lead-206 for each uranium-238", grid=True)
    curve(c, lambda t, _: at(*place(t)), lambda t: t, 0, 2.6, colour=CURVE, width=2.0)
    for t in (0.5, 1.0, 1.5, 2.0, 2.5):
        x, y = at(*place(t))
        dot(c, x, y, CURVE, 0.06)
        words(c, x - 0.3, y + 0.36, f"{t:.1f}", colour=CURVE)
    for k, (u, v) in CRYSTALS.items():
        x, y = at(u, v)
        ring(c, x, y, INK, 0.11)
        words(c, x + 0.35, y - 0.12, rf"\textbf{{{k}}}")
    says(c, 13.35, 0.2, "invented points")
