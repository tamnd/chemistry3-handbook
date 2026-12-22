"""F2, Chapter 9, fig:tlc-staircase. Height and time of the front and of one molecule each of the blue and the yellow, with chance."""

import random

from _f2_09 import BLUE, WATER, YELLOW

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STEPS = 60


def walk(share, seed):
    """A walk of 60 short times. In the water the molecule goes one step up, on the paper none. The numbers of the two kinds are fixed, the order is chance."""
    up = [1] * round(share * STEPS) + [0] * (STEPS - round(share * STEPS))
    random.Random(seed).shuffle(up)
    pts = [(0, 0)]
    for i, u in enumerate(up):
        pts.append((i + 1, pts[-1][1] + u))
    return pts


BLUE_WALK, YELLOW_WALK = walk(36 / 52, 4), walk(0.25, 9)
assert abs(BLUE_WALK[-1][1] / STEPS - 0.69) < 0.02 and YELLOW_WALK[-1][1] / STEPS == 0.25


@figure("f2-09-staircase", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of height against time. The front is a straight line that rises steeply. The blue molecule climbs in steps with short rests and ends at about 0.7 of the height of the front. "
            "The yellow molecule rests for long times between its steps and ends at a quarter of the height of the front.")
def staircase(c):
    f = ph.Frame(c, (0, 78), (0, 64))
    f.axes("", "", xticks=[], yticks=[], over=(1.5, 1.5), grid=False)
    c.path(f.pts([0, STEPS], [0, STEPS]), color=WATER, width=1.4, dash="dashed")
    for pts, colour in ((BLUE_WALK, BLUE), (YELLOW_WALK, YELLOW)):
        c.path(f.pts(*zip(*pts, strict=True)), color=colour, width=1.8)
    c.text(f(61.5, 60), "front", pos="right", gap=0)
    c.text(f(61.5, BLUE_WALK[-1][1]), "blue", pos="right", gap=0)
    c.text(f(61.5, YELLOW_WALK[-1][1]), "yellow", pos="right", gap=0)
    c.text(f(38, -4), "time", gap=0)
    c.text(f(0.8, 66), "height", pos="right", gap=0)
    c.text(f(24, 57), "simulated", pos="center", gap=0, size="footnotesize", color="mutedtext")
