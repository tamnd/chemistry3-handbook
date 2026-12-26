"""F7, Chapter 8, fig:wig-own-band. Carbon dioxide with a band for each bond, which is wrong, and with two patterns, which is right."""

import numpy as np
from _f7 import page
from _f7_08 import RIGHT, STRETCH, WRONG, ball_and_stick, cross, hook, ruler

from chb.figlib import FULL, figure

LINE = [(0, 0, 0), (0, -1.16, 0), (0, 1.16, 0)]
BOTH = np.array([[0, 0, 0], [0, -1, 0], [0, 1, 0]])
TURNS = np.array([[0, 1, 0], [0, -2 * 0.375, 0], [0, -2 * 0.375, 0]]) * 0.8      # the masses 12 and 16 keep the middle at rest
MIXED = np.array([TURNS[0], [0, -0.3, 0], [0, -0.3, 0]])


@figure("f7-08-each-bond-its-own-band", size=(FULL, 2.5), kind="drawing",
        alt="Left, with a cross: carbon dioxide twice, each time with one bond in colour, and one band under each of them, with question marks. Right, with a hook: carbon dioxide with both oxygen atoms going outward, at 1333, and carbon dioxide with the carbon atom going to the right and both oxygen atoms to the left, at 2349.")
def own_band(c):
    page(c, FULL, 2.5)
    c.segment((6.3, 0.4), (6.3, 6.1), color="light", width=0.9)
    cross(c, (0.5, 5.85))
    hook(c, (6.9, 5.85))
    c.text((3.3, 5.85), "one band for each bond", color=WRONG)
    c.text((10.1, 5.85), "one band for each pattern", color=RIGHT)
    for k, y in enumerate((4.7, 3.4)):
        v = (0, 0, 1.0, (3.2, y))
        at = ball_and_stick(c, v, "COO", LINE, [(0, 1), (0, 2)])
        a, b = at[0], at[1 + k]
        s = 1 if k else -1
        c.segment((a[0] + s * 0.27, y), (b[0] - s * 0.27, y), color=WRONG, width=3.2)
        c.label((3.2 + s * 0.6, y + 0.42), "?", pos="center", color=WRONG)
    x = ruler(c, 1000, 2500, 0.6, 5.9, 1.25, 500)
    for v in (1700, 2000):
        c.segment((x(v), 1.27), (x(v), 2.2), color=WRONG, width=2.2, dash="dashed")
    for y, u, word in ((4.7, BOTH, 1333), (3.4, MIXED, 2349)):
        ball_and_stick(c, (0, 0, 1.35, (9.5, y)), "COO", LINE, [(0, 1), (0, 2)], u, 0.6, color=STRETCH)
        c.label((12.9, y), str(word), pos="center", color=STRETCH)
    x = ruler(c, 1000, 2500, 7.2, 12.5, 1.25, 500)
    for v in (1333, 2349):
        c.segment((x(v), 1.27), (x(v), 2.2), color=STRETCH, width=3.0)
    assert abs(12.0 * MIXED[0][1] + 15.995 * 2 * MIXED[1][1]) < 0.02
