"""T2, Chapter 4, fig:mfx-no-jump-in-potential. Oxygen from air into water: the concentration has a step at the boundary, the chemical potential has none."""

from _t2 import BACK, MOLECULES, WATER, page, words
from _t2_04 import ROOM, math, rect

from chb.figlib import FULL, figure

S = 0.25                                                            # drawn; for oxygen it is 0.032
AIR, SEA = [1 - 0.12 * k / 40 for k in range(41)], [0.88 - 0.62 * k / 40 for k in range(41)]
MU = [1 + math.log(v) / 1.6 for v in AIR + SEA]
assert min(MU) > 0 and abs(MU[40] - MU[41]) < 1e-9


@figure("t2-04-no-jump-in-potential", size=(FULL, 2.8), kind="graph",
        alt="Two panels with a film of air and a film of water. On the left the concentration falls a little in the air, jumps down "
            "at the boundary and falls on in the water. On the right the chemical potential falls through both films and has only a "
            "bend at the boundary.")
def views(c):
    page(c, FULL, 2.8)
    for x, name, left, right in ((0.7, "concentration", AIR, [S * v for v in SEA]), (7.3, "chemical potential", MU[:41], MU[41:])):
        x1, x2 = x + 2.7, x + 5.4
        rect(c, x, 1.4, x1, 5.9, colour=None, fill=ROOM, k=0.9, width=0, layer=BACK)
        rect(c, x1, 1.4, x2, 5.9, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
        c.arrow((x, 1.4), (x, 6.2), color="ink", width=0.8)
        c.segment((x, 1.4), (x2, 1.4), color="ink", width=0.8)
        h = lambda v: 1.4 + 4.2 * v                                    # noqa: E731
        c.path([(x + 2.7 * k / 40, h(v)) for k, v in enumerate(left)], color=MOLECULES, width=2.0)
        c.path([(x1 + 2.7 * k / 40, h(v)) for k, v in enumerate(right)], color=MOLECULES, width=2.0)
        if abs(left[-1] - right[0]) > 0.01:
            c.segment((x1, h(left[-1])), (x1, h(right[0])), color=MOLECULES, width=1.0, dash="dashed")
            words(c, x1 + 0.2, 3.7, "the jump", pos="right", colour=MOLECULES)
        else:
            words(c, x1 + 0.2, 5.3, "no jump", pos="right", colour=MOLECULES)
        words(c, x + 2.7, 6.55, name)
        words(c, x + 1.35, 1.0, "air", colour=ROOM)
        words(c, x1 + 1.35, 1.0, "water", colour=WATER)
    words(c, 13.2, 0.4, "a drawing: the jump of oxygen is larger", pos="left", colour="mutedtext")
