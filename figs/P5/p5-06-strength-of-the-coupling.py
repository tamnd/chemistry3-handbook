"""P5, Chapter 6, fig:nmd-slide. The two dances of two balls when the spring between them gets stronger."""

import math

from _p5 import SHAKE, page, says
from _p5_06 import ball, spring

from chb.figlib import figure


def fast(x):
    """Against each other: the middle spring is stretched from both sides."""
    return math.sqrt(1 + 2 * x)


assert fast(0) == 1 and abs(fast(0.5) - math.sqrt(2)) < 1e-12


@figure("p5-06-strength-of-the-coupling", size=(5.3, 2.5), kind="graph",
        alt="The frequency of two dances against the strength of the middle spring from 0 to 1. The dance in step stays at 1. The dance against each other rises from 1 to 1.73. A small drawing beside each curve shows the two balls with their arrows.")
def slide(c):
    page(c, 5.3, 2.5)
    x0, x1, y0 = 1.6, 8.6, 1.25
    fx, fy = lambda x: x0 + (x1 - x0) * x, lambda y: y0 + (y - 0.8) * 4.4
    c.segment((x0, y0), (x1, y0), width=0.8)
    c.segment((x0, y0), (x0, 5.9), width=0.8)
    for t in (0, 0.5, 1):
        c.segment((fx(t), y0), (fx(t), y0 - 0.1), width=0.8)
        c.text((fx(t), y0 - 0.12), rf"\strut {t:g}", pos="below", size="small", gap=0)
    for t in (1.0, 1.4, 1.8):
        c.segment((x0, fy(t)), (x0 - 0.1, fy(t)), width=0.8)
        c.text((x0 - 0.15, fy(t)), rf"\strut {t:.1f}", pos="left", size="small", gap=0)
    c.text((fx(0.5), 0.72), r"\strut middle spring divided by outer spring", pos="below", size="small", gap=0)
    c.text((x0 + 0.15, 5.85), r"\strut frequency (one ball on its spring = 1)", pos="right", size="small", gap=0)
    c.path([(fx(k / 60), fy(fast(k / 60))) for k in range(61)], color=SHAKE, width=1.6)
    c.segment((fx(0), fy(1)), (fx(1), fy(1)), color="ink", width=1.6)
    for y, words, s in ((fy(fast(1)), "against each other", -1), (fy(1.0), "in step", 1)):
        c.segment((9.0, y + 0.1), (9.0, y + 0.5), width=1.2)
        c.segment((13.0, y + 0.1), (13.0, y + 0.5), width=1.2)
        for a, b, h in ((9.0, 10.05, 0.1), (10.45, 11.55, 0.06), (11.95, 13.0, 0.1)):
            spring(c, (a, y + 0.3), (b, y + 0.3), turns=5, height=h, width=0.8, lead=0.06)
        ball(c, 10.25, y + 0.3, 0.2)
        ball(c, 11.75, y + 0.3, 0.2)
        c.arrow((10.05, y + 0.72), (10.55, y + 0.72), color=SHAKE, width=1.3)
        c.arrow((11.75 - 0.25 * s, y + 0.72), (11.75 + 0.25 * s, y + 0.72), color=SHAKE, width=1.3)
        c.text((11.0, y - 0.12), r"\strut " + words, size="small", pos="below", gap=0)
    says(c, 13.2, 0.3, "calculated")
