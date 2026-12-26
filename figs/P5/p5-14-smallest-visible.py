"""P5, Chapter 14, fig:unk-smallest. One line at half the limit, at the limit and at twice the limit, in the same noise."""

import math
import random

from _p5_14 import BLUE, FULL, RED, Frame, base, figure, gauss, page, say, says, side

H = 2.75


def found(m):
    """How many of 100 tries give a signal over three times the noise, when the middle of the signal is m times this height."""
    return 100 * 0.5 * (1 + math.erf(3 * (m - 1) / math.sqrt(2)))


assert [round(found(m)) for m in (0.5, 1, 2)] == [7, 50, 100]


@figure("p5-14-smallest-visible", size=(FULL, H), kind="graph",
        alt="Three curves with the same noise. A line in the middle is 1.5, 3 and 6 times as high as the noise. A dashed line stands at three times the noise. Below stand the words found in 7, in 50 and in 100 of 100 tries.")
def draw(c):
    page(c, FULL, H)
    for k, (m, seed) in enumerate(((0.5, 11), (1, 4), (2, 8))):
        dice = random.Random(seed)
        f = Frame(c, (0, 60), (-3, 10.5), (1.0 + 4.2 * k, 1.75, 4.7 + 4.2 * k, 5.5))
        c.path([f(i, 3 * m * gauss(i, 30, 5) + dice.gauss(0, 1)) for i in range(61)], width=0.9)
        c.segment(f(0, 3), f(60, 3), color=RED, width=0.9, dash="dashed")
        c.arrow(f(0, -3), f(60, -3) + (0.15, 0), width=0.8)
        side(c, f, "", (0, 3, 6) if not k else (), over=0.2)
        c.arrow(f(30, 10.3), f(30, (4.6, 5.0, 8.0)[k]), color=BLUE, width=1.0)
        say(c, 2.85 + 4.2 * k, 6.05, ("half the limit", "the limit", "twice the limit")[k], pos="center")
        say(c, 2.85 + 4.2 * k, 1.35, f"found in {found(m):.0f} of 100 tries", pos="center", color=BLUE)
    say(c, 0.1, 6.65, "missing light, in units of the noise", color="mutedtext")
    say(c, 0.1, 0.3, "wavenumber, without a scale", color="mutedtext")
    says(c, 13.3, 0.3, "calculated, with invented noise")
