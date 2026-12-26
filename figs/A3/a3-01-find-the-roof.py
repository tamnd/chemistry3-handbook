"""A3, Chapter 1, fig:ins-find-roof. A peak of 0.5 V and one of 0.02 V before the amplifier, a roof at 1 V, and the gains 1 and 20.
The page has interactive/find-the-roof with the same numbers."""

import math
import random

from _a3 import ANALYTE, DISTURB, model, page
from _a3_01 import plot
from chb.figlib import FULL, figure

LARGE, SMALL, ROOF = 0.5, 0.02, 1.0
random.seed(3)
NOISE = [random.gauss(0, 0.012) for _ in range(401)]


def peaks(t):
    return LARGE * math.exp(-((t - 3) / 0.45) ** 2) + SMALL * math.exp(-((t - 7) / 0.45) ** 2)


@figure("a3-01-find-the-roof", size=(FULL, 2.5), kind="graph",
        alt="Two graphs of a signal with a roof at 1 volt. Left, with the gain 1: the large peak is 0.5 volts high, and at the place of the small one there is "
            "hardly more than the noise. Right, with the gain 20: the small peak is clear, 0.4 volts high, and the large one is cut off flat at the roof. A model.")
def gains(c):
    page(c, FULL, 2.5)
    for k, gain in enumerate((1, 20)):
        a = 1.0 + 6.55 * k
        f = plot(c, (a, 1.0, a + 5.7, 4.9), (0, 10), (-0.05, 1.2), (), (0, 0.5, 1), "time", "voltage, V" if k == 0 else "", drop=0.4)
        c.text((a + 2.85, 5.85), f"gain {gain}")
        c.segment(tuple(f(0, ROOF)), tuple(f(10, ROOF)), color=DISTURB, width=1.0, dash="dashed")
        c.text(tuple(f(9.9, ROOF + 0.09)), "roof", pos="left", color=DISTURB, gap=0)
        c.path([tuple(f(i / 40, min(ROOF, gain * peaks(i / 40) + NOISE[i]))) for i in range(401)], color=ANALYTE, width=1.2)
    model(c, 13.3, 5.85)
