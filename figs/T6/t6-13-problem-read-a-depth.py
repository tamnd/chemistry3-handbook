"""T6, Chapter 13, problems. The light in an invented solution."""

from _t6 import curve, page, plot, says
from _t6_13 import left

from chb.figlib import BACK, FULL, figure

H = 2.6


@figure("t6-13-problem-read-a-depth", size=(FULL, H), kind="graph",
        alt="The share of the light that is left against the depth in millimetres, with a fine grid. The curve starts at 1, passes 0.5 at 1.5 millimetres, 0.25 at 3.0 and 0.125 at 4.5, and is at 0.06 at 6 millimetres.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 11.4, 5.4), (0, 6), (0, 1), (0, 1, 2, 3, 4, 5, 6), (0, 0.2, 0.4, 0.6, 0.8, 1), "depth, mm", "light left", grid=True)
    for k in range(6):
        c.segment(at(k + 0.5, 0), at(k + 0.5, 1), color="light", width=0.4, layer=BACK)
    for k in range(5):
        c.segment(at(0, 0.2 * k + 0.1), at(6, 0.2 * k + 0.1), color="light", width=0.4, layer=BACK)
    curve(c, at, lambda d: 0.5 ** (d / 1.5), 0, 6, colour="#B45309", width=2.4)
    says(c, 13.35, 0.2, "invented, computed")
