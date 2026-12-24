"""F7, Chapter 5, fig:mtx-pattern-one. Three equal numbers on the atoms, before and after a turn and a mirror."""

import numpy as np
from _f7 import MIRROR, TURN, page
from _f7_05 import ATOM, TEX, colour, pattern, polar

from chb.figlib import FULL, figure


@figure("f7-05-pattern-one-one-one", size=(FULL, 1.75), kind="drawing",
        alt="Three pictures of the places 1, 2 and 3, each with a filled blue ball and the number 1. The first is the start, the second is after the turn C 3 and the third after the mirror sigma 1. All three look the same.")
def one_one_one(c):
    page(c, FULL, 1.75)
    for k, name in enumerate(("E", "C3", "s1")):
        at, v = (2.0 + 4.6 * k, 2.35), ATOM[name] @ np.ones(3)
        assert list(v) == [1, 1, 1]
        if name == "s1":
            c.segment(polar(1.45, 180, at), polar(1.3, 0, at), color=MIRROR, width=1.2, dash="dashed")
        pattern(c, at, v, 1.05, 0.44, places=True)
        c.text((at[0] + 0.15, 0.4), ("the start", "after the turn", "after the mirror")[k], size="small", tick=True)
        if k:
            c.arrow((at[0] - 2.55, 2.35), (at[0] - 1.65, 2.35), color=colour(name), width=1.5)
            c.label((at[0] - 2.1, 2.75), TEX[name], pos="center", color=colour(name))
    assert TURN
