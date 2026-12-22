"""F1, Chapter 9, fig:eig-level-triangle. Half of the gap and the coupling as the short sides of a triangle, and the levels beside it."""

import math

from _f1_09 import FIRST, KEEP, OTHER, SECOND

from chb.figlib import WIDE, figure

D, B = 0.9, 1.2                                        # half of the old gap and the size of the coupling
R = math.hypot(D, B)
assert math.isclose(R, 1.5)


@figure("f1-09-level-triangle", size=(WIDE, 2.3), kind="drawing",
        alt="Left: two levels with the gap 2 d, and right of them two levels with a wider gap and the same middle. Right: a triangle with a "
            "right angle; the upright side is d, half of the old gap, the level side is the coupling, and the long side is half of the "
            "new gap.")
def level_triangle(c):
    c.path([(-0.2, 0), (5.2, 0)], color="muted", width=0.7, dash="dashed")
    c.text((-0.3, 0), "middle", pos="left", gap=0, color="muted")
    for s, k, w in ((-1, FIRST, "E_1"), (1, SECOND, "E_2")):
        c.path([(0.2, s * D), (1.6, s * D)], color=k, width=2.4)
        c.label((0.9, s * D + 0.32 * s), w, pos="center", color=k)
        c.path([(1.6, s * D), (3.4, s * R)], color="muted", width=0.7, dash="dotted")
        c.path([(3.4, s * R), (4.8, s * R)], color=KEEP if s < 0 else OTHER, width=2.4)
    c.text((4.1, R + 0.32), "with the coupling", pos="center", gap=0)
    c.text((0.9, R + 0.32), "without", pos="center", gap=0)
    p, q, r = (6.6, -0.6), (6.6 + 2 * B, -0.6), (6.6 + 2 * B, -0.6 + 2 * D)
    c.region([p, q, r], color="light", k=0.4)
    c.path([p, q], color="ink", width=1.6)
    c.path([q, r], color=SECOND, width=2.4)
    c.path([p, r], color=OTHER, width=2.4)
    c.path([(q[0] - 0.22, q[1]), (q[0] - 0.22, q[1] + 0.22), (q[0], q[1] + 0.22)], color="ink", width=0.8)
    c.label((6.6 + B, -0.95), "|\\beta|", pos="center")
    c.text((q[0] + 0.12, 0.45), "half of the", pos="right", gap=0, color=SECOND)
    c.text((q[0] + 0.12, 0.08), "old gap", pos="right", gap=0, color=SECOND)
    c.text((7.1, 1.05), "half of the", pos="center", gap=0, color=OTHER)
    c.text((7.1, 0.68), "new gap", pos="center", gap=0, color=OTHER)
    c.view(-1.6, 11.2, -1.95, 2.1)
