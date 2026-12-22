"""F1, Chapter 8, fig:vec-ice-neighbours. One oxygen in ice with its four neighbours, the distances and two angles."""

import numpy as np
from _f1_08 import NEAR, OXYGEN, SUM, Stage, between, place

from chb.figlib import WIDE, figure

HERE = place(OXYGEN)
WAYS = [place(p) - HERE for p in NEAR]
assert [f"{np.linalg.norm(w):.3f}" for w in WAYS] == ["2.755", "2.755", "2.755", "2.765"]
assert f"{between(WAYS[0], WAYS[1]):.1f}" == "109.7" and f"{between(WAYS[0], WAYS[3]):.1f}" == "109.2"


@figure("f1-08-ice-neighbours", size=(WIDE, 2.9), kind="molecule-3d",
        alt="An oxygen atom with four others around it. One is straight above it at 2.765 angstrom. Three are a little below it and all "
            "around, each at 2.755 angstrom. The angle between two lower ways is 109.7 degrees, and between a lower one and the upper one 109.2 degrees.")
def ice_neighbours(c):
    s = Stage(c, turn=38, tilt=14, scale=1.15)
    o = np.zeros(3)
    for w in WAYS:
        s.line(o, w, color=SUM, width=2.2)
        s.ball(w, "O", 0.32, lift=0.3)
    s.ball(o, "O", 0.32, lift=0.3)
    s.show()
    spots = [np.array(s.at(w)) for w in WAYS]
    for spot in spots:
        far = "2.765" if spot[1] > 1 else "2.755"
        c.text(tuple(spot), far, pos="right" if spot[1] > 1 else "below", gap=12, color=SUM)
