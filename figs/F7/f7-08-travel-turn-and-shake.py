"""F7, Chapter 8, fig:wig-sorted. The nine ways of water in three columns."""

import numpy as np
from _f7 import SAME, TURN, page
from _f7_08 import STRETCH, WATER, around_middle, pattern

from chb.figlib import FULL, figure

COLUMNS = ((2.3, "travel", SAME), (6.75, "turn", TURN), (11.2, "shake", STRETCH))


@figure("f7-08-travel-turn-and-shake", size=(FULL, 3.2), kind="drawing",
        alt="Nine small molecules of water in three columns. Travel: all three atoms have the same arrow, along x, along y or along z. Turn: the arrows go round the axis x, y or z. Shake: a bend, both bonds longer, and one bond longer and one shorter.")
def sorted_ways(c):
    page(c, FULL, 3.2)
    for x, words, color in COLUMNS:
        c.text((x, 7.65), words, color=color, tick=True)
    for x in (4.5, 9.0):
        c.segment((x, 0.4), (x, 7.8), color="light", width=0.9)
    for k, way in enumerate(np.eye(3)):
        y = 6.35 - 2.35 * k
        ways = (np.array([way] * len(WATER)), around_middle("water", way), None)
        for (x, _, color), u in zip(COLUMNS, ways, strict=True):
            tilted = u is not None
            pattern(c, "water", k, (x, y), 1.15, 0.45 if color == TURN else 0.68, turn=28 if tilted else 0, tilt=20 if tilted else 0, arrows=u, color=color)
        for x in (0.45, 4.9):
            c.label((x, y - 0.25), "xyz"[k], pos="center", color="mutedtext")
