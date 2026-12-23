"""P4, Chapter 1, fig:rat-tangent-chord-and-curve. Three ways to the slope at the start, on one computed decay of order one."""

import math

from _p4_01 import FORWARD, FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

X = 0.4                                                # the part that has reacted at the end of the chord
KT = -math.log(1 - X)
SLOPE = X / KT                                         # of the chord, in units of k c0
MID = 1 - X / 2                                        # the mean concentration, and also the true slope there
assert round(100 * (1 - SLOPE)) == 22 and round(100 * (1 - SLOPE / MID)) == 2
y = lambda u: math.exp(-u)                             # noqa: E731


@figure("p4-01-tangent-chord-and-curve", size=(FULL, 2.3), kind="graph",
        alt="Three times the same curve that falls. Left, a chord from the first point to the point where 40 percent have reacted, beside "
            "the steeper true slope at the start: 22 percent too low. Middle, the same chord, now given to its mean concentration, "
            "where it runs along the tangent: 2 percent too low. Right, the tangent at the start itself, taken from the whole curve.")
def ways(c):
    page(c, FULL, 2.3)
    for j, (head, foot) in enumerate((("chord, for the start", "22 percent too low"), ("chord, for its middle", "2 percent too low"),
                                      ("the whole curve", "right"))):
        x0 = 0.6 + 4.5 * j
        f = frame(c, (0, 1.6), (0, 1.08), (x0, 1.15, x0 + 3.6, 4.75))
        f.axes("t", "c", xticks=(), yticks=(), over=0.22, grid=False)
        f.curve(y, 0, 1.55, color=USED, width=1.0)
        if j != 1:
            c.segment(f(0, 1), f(0.95, 0.05), color=FORWARD, width=1.0, dash="dashed" if j == 0 else None)
        if j < 2:
            c.segment(f(0, 1), f(KT, 1 - X), color=HIDDEN, width=1.6)
            for u, v in ((0, 1), (KT, 1 - X)):
                c.point(f(u, v), color=HIDDEN, r=2.4)
        else:
            c.point(f(0, 1), color=FORWARD, r=2.4)
        if j == 1:
            m = -math.log(MID)
            c.segment(f(m - 0.22, MID + 0.22 * MID), f(m + 0.75, MID - 0.75 * MID), color=FORWARD, width=0.9, dash="dashed")
            c.point(f(m, MID), color=FORWARD, hollow=True, r=3.0)
        c.text((x0 + 1.8, 5.45), head, pos="center")
        c.text((x0 + 1.8, 0.45), foot, pos="center", color=HIDDEN if j < 2 else FORWARD)
