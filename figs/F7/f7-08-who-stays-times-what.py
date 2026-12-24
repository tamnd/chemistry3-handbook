"""F7, Chapter 8, fig:wig-water-table. Atoms that stay, times the number of the move, for the four moves of water."""

import math

from _f7 import MIRROR, TURN, colour, group, move, page
from _f7_08 import CLASS, HEAD, RIGHT, WATER, act, ball_and_stick, counted, mark, square, tint, whole

from chb.figlib import FULL, figure


@figure("f7-08-who-stays-times-what", size=(FULL, 2.7), kind="drawing",
        alt="Four columns for the moves E, C2, sigma x z and sigma y z, each with a small molecule of water. Green rings mark the atoms that stay. Atoms that stay: 3, 1, 1, 3. Number of the move: 3, minus 1, 1, 1. Product: 9, minus 1, 1, 3.")
def times(c):
    page(c, FULL, 2.7)
    n = counted("C2v", WATER)
    for y, words in ((2.55, "atoms that stay"), (1.75, "number of the move"), (0.75, "product")):
        c.text((0.3, y), words, pos="right", gap=0)
    c.segment((0.3, 1.25), (13.1, 1.25), width=0.9)
    c.segment((0.3, 3.0), (13.1, 3.0), color="light", width=0.9)
    c.label((1.6, 6.3), group("C2v"), pos="center")
    for k, (_, name) in enumerate(HEAD["C2v"]):
        x, m = 4.95 + 2.4 * k, CLASS["C2v"][k][0]
        c.label((x, 6.3), move(name), pos="center", color=colour(name))
        if name == "s(yz)":
            square(c, (x - 1.08, 3.4), (x + 1.08, 5.65), color=MIRROR, fill=tint(MIRROR, 0.9), width=1.0, dash="dashed")
        if name in ("C2", "s(xz)"):
            c.segment((x, 3.35), (x, 5.45), color=TURN if name == "C2" else MIRROR, width=1.3, dash="solid" if name == "C2" else "dashed")
        if name == "C2":
            mark(c, (x, 5.62), 2)
        ring = [i for i, p in enumerate(WATER) if math.dist(act(m, p), p) < 1e-6]
        assert len(ring) == round(n["stay"][k])
        ball_and_stick(c, (0, 0, 0.95, (x, 4.75)), "OHH", WATER, [(0, 1), (0, 2)], ring=ring)
        for y, key in ((2.55, "stay"), (1.75, "times"), (0.75, "all")):
            c.label((x, y), whole(n[key][k]), pos="center", color=RIGHT if key == "stay" else "ink")
    assert [whole(v) for v in n["all"]] == ["9", "-1", "1", "3"]
