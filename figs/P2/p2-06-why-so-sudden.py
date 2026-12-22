"""P2, Chapter 6, fig:fas-why-so-sudden. Within a second the iodine passes the least amount that the eye can see."""

import math

import numpy as np
from _p2_06 import IODINE, KS, RATE3, STARCH

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

SEEN = 2e-5              # mol/L, the least iodine that shows with starch at 20 °C, a round number
FAST = 1e7 * KS          # L/(mol s), a choice: the paper gives no number for the fast step


def iodine(t):
    """The iodine t seconds after the vitamin C ends (mol/L). Near the switch iodine is made at the steady rate r, so
    b - c = r t, and the fast step keeps k1 b c = r. These two equations give b."""
    d = RATE3 * t
    return (d + math.sqrt(d * d + 4 * RATE3 / FAST)) / 2


@figure("p2-06-why-so-sudden", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="A graph with a log axis: the concentration of iodine against the time from the end of the vitamin C, from "
            "3 seconds before to 3 seconds after. The iodine is far below the line that the eye can see, then it jumps "
            "up through this line 0.7 seconds after the vitamin C ends.")
def why_so_sudden(c):
    low, high = -8, -4
    t = np.linspace(-3, 3, 241)
    cross = SEEN / RATE3 - 1 / (FAST * SEEN)
    assert abs(iodine(cross) - SEEN) < 1e-9 and round(cross, 1) == 0.7
    pl.plot_frame(c, -3, 3, low, high, x="t", y="c", xunit="s", yunit="mol/L", xticks=range(-3, 4),
                  yticks=range(low, high + 1), yticklabels=[f"10^{{{k}}}" for k in range(low, high + 1)])
    y = math.log10(SEEN)
    c.region([(-3, y), (3, y), (3, high), (-3, high)], color=STARCH, k=0.82)
    c.segment((-3, y), (3, y), color=STARCH, width=0.8, dash="dashed")
    c.text((-2.9, y), "the eye sees blue", pos="above right", color=STARCH)
    c.curve([(x, math.log10(iodine(x))) for x in t], color=IODINE, width=1.6)
    c.text((-2.2, math.log10(iodine(-2.2))), "iodine", pos="above", color=IODINE)
    c.point((cross, y), color=IODINE, r=2.2)
    c.helper((cross, low), (cross, y))
    c.text((cross, -6.6), f"{cross:.1f} s", pos="right", gap=4)
    c.helper((0, low), (0, math.log10(iodine(0))))
    c.text((0, -7.4), "the vitamin C ends", pos="left", gap=4)
