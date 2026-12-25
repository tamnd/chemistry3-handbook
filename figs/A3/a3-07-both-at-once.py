"""A3, Chapter 7, fig:ift-both-at-once. A line of fixed place and one that moves: 1000 and 1100, the second half as high."""

from _a3_07 import (
    ONE,
    TWO,
    WRONG,
    curve,
    foothold,
    frame,
    line,
    model,
    page,
    say,
    seen,
    total,
    under,
)
from chb.figlib import FULL, figure


@figure("a3-07-both-at-once", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Above, the sum of two waves over 400 micrometres. It swells each 100 micrometres, and between the swells a third of the swing is left. Below, two lines at 1000 and 1100, the second half as high.")
def both_at_once(c):
    page(c, FULL, 3.1)
    lines = [(1000, 1.0), (1100, 0.5)]
    model(c, 13.3, 7.6)
    g = frame(c, (0, 400), (-1.6, 1.6), (0.6, 4.8, 13.0, 7.2))
    line(c, g, 0, 0, 400, 0)
    curve(c, g, lambda t: total(lines, 1e-4 * t), "ink", 1.0, n=1800)
    foothold(c, g, (0, 100, 200, 300, 400), drop=0.32)
    say(c, 6.8, 4.0, "path difference in micrometres", small=True, hue="muted")
    c.segment((g(100, 0)[0], 7.35), (g(200, 0)[0], 7.35), color=WRONG, width=1.2)
    say(c, g(150, 0)[0], 7.6, "from swell to swell: 100", small=True, hue=WRONG)
    h = frame(c, (950, 1250), (0, 1.1), (0.6, 1.2, 13.0, 3.2))
    under(c, h, lambda v: seen(lines[:1], 0.04, v), ONE, 0.8, n=500, width=1.5)
    under(c, h, lambda v: seen(lines[1:], 0.04, v), TWO, 0.8, n=500, width=1.5)
    foothold(c, h, (950, 1000, 1050, 1100, 1150, 1200, 1250), drop=0.32)
    say(c, 6.8, 0.35, "waves in one centimetre", small=True, hue="muted")
