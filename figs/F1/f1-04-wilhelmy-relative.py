"""F1, Chapter 4, fig:slo-wilhelmy-relative. The slope against the distance from the end: a straight line through zero."""

import numpy as np
from _f1_04 import END, OTHER, SLOPE, TURN, steps

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LEFT = np.array([(x + y) / 2 - END for x, y in zip(TURN, TURN[1:], strict=False)])
RATE = np.array([-s for _, _, s in steps()])
WAIT = np.array([b - a for a, b, _ in steps()])
RATIO = float((LEFT * RATE).sum() / (LEFT * LEFT).sum())
assert round(RATIO, 4) == 0.0032
OFF = (RATE - RATIO * LEFT) / (0.1 * 2 ** 0.5 / WAIT)  # how many errors each point lies above the line
HIGH = (LEFT > 18.5) & (LEFT < 32)
assert HIGH.sum() == 4 and [round(float(x)) for x in OFF[HIGH]] == [3, 4, 6, 6] and [round(float(x), 1) for x in OFF[-2:]] == [-2.2, -3.6]


@figure("f1-04-wilhelmy-relative", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="The size of the slope against the distance of the angle from its end, for the nineteen pairs of neighbours. The points "
            "lie around a straight line through zero with the slope 0.0032 per minute.")
def wilhelmy_relative(c):
    ph.plot_frame(c, 0, 70, 0, 0.225, x="", y="", xticks=(0, 10, 20, 30, 40, 50, 60, 70), yticks=(0, 0.05, 0.10, 0.15, 0.20),
                  yticklabels=("0", "0.05", "0.10", "0.15", "0.20"))
    c.segment((0, 0), (68, 68 * RATIO), color=OTHER, width=1.4)
    grain = 0.1 * 2 ** 0.5 / WAIT                      # the error of each slope for 0.1 degrees in a reading
    for x, y, e in zip(LEFT, RATE, grain, strict=True):
        c.segment((x, y - e), (x, y + e), color=SLOPE, width=0.8)
    c.points(list(zip(LEFT, RATE, strict=True)), color=SLOPE, r=2.2)
    c.label((30, 0.062), r"0.0032\,/\mathrm{min}", pos="right", color=OTHER)
    c.text((1, 0.212), "size of the slope (°/min)", pos="right", gap=0)
    c.text((69, 0.012), "distance from the end (°)", pos="left", gap=0)
