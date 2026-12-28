"""T6, Chapter 11, section 2. Check: three beds and three curves."""

# names
import math

from _t6 import REAL, TANK, TUBE, curve, page, plot, says, words

from chb.figlib import FULL, figure
# end

H = 2.7


def later(n, u):
    """The share still to come after u mean times, for n equal tanks in a row."""
    s = q = 1.0
    for k in range(1, n):
        q *= n * u / k
        s += q
    return math.exp(-n * u) * s


@figure("t6-11-check-which-column", size=(FULL, H), kind="graph",
        alt="Three curves of the share still to come against the time in mean times. Curve a falls steeply near 1. Curve b falls slowly between 0.3 and 2. Curve c starts to fall at once and has a long tail to 3.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 9.0, 5.6), (0, 3), (0, 1), (0, 1, 2, 3), (0, 0.5, 1), "time in mean times", "share still to come", grid=True)
    for n, colour, name, u, v in ((100, TUBE, "a", 0.72, 0.86), (6, REAL, "b", 0.53, 0.72), (1, TANK, "c", 0.27, 0.62)):
        curve(c, at, lambda x, n=n: later(n, x), 0, 3, colour=colour, width=2.2, n=240)
        words(c, *at(u, v), name, colour=colour)
    for k, t in enumerate(("1: a column 100 grains high", "2: a column 6 grains high", "3: a stirred tank")):
        words(c, 9.5, 4.6 - 0.75 * k, t, pos="right", gap=0)
    says(c, 13.35, 0.35, "model curves")
