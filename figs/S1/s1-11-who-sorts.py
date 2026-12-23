"""S1, Chapter 11, fig:new-who-sorts. A magnet, a worker with gloves and a net: three ways to sort old things."""

import numpy as np
from _s1 import FLOOR, INK, PEOPLE, Art, box, drop, ground, page, person, spline, strip, thing, tube
from _s1_07 import big_magnet
from _s1_11 import MASH, MASH_LINE, can, mash, news, rail

from chb.figlib import FULL, figure

COLOURS = "real"
PEOPLE.setdefault("sorter", dict(skin="#8D5B3E", hair="#23202A", top="#F08A24", legs="#3D66A8", shoe="#4A3B30", s=1.0))
GLOVE = "#F2C230"


def belt(c, b, y):
    """A belt through the whole picture with its top at y."""
    a = Art(c)
    a.shape([(b[0] + 0.03, y - 0.42), (b[2] - 0.03, y - 0.42), (b[2] - 0.03, y), (b[0] + 0.03, y)], "#6B7480", INK, 1.2)
    rail(a.sub((0, y - 0.62)), 0.2, np.arange(b[0] + 0.45, b[2] - 0.2, 0.85))


@figure("s1-11-who-sorts", size=(FULL, 2.75), kind="story",
        alt="Three numbered pictures. One: a round magnet over a moving belt holds two steel cans, and a can of aluminium and a plastic bottle stay on the belt. Two: a worker with a helmet and thick yellow "
            "gloves takes a rubber boot out of old newspapers on a belt. Three: grey mash falls through a net into a tub, and small red pieces of plastic stay on the net.")
def who_sorts(c):
    page(c, FULL, 2.75)
    b1, b2, b3 = strip(c, 3, FULL, 2.75)
    for b in (b1, b2, b3):
        ground(c, *b, floor=0.6, wall=None, under=FLOOR)
    x = b1[0]
    belt(c, b1, 1.75)
    big_magnet(c, (x + 2.05, 6.9), 5.0, 1.15)
    for dx, t in ((1.45, 0), (2.7, 0)):
        can(Art(c, (x + dx, 5.0 - 2.5 * 0.55), 0.55, turn=t), "steel", sign=False)
    can(Art(c, (x + 1.05, 1.75), 0.55), "aluminium", sign=False)
    thing(Art(c, (x + 3.1, 1.75), 0.68), "bottle", "plastic")
    x = b2[0]
    p = person(c, "sorter", (x + 2.0, 0.35), 0.86, left=(-1.35, 2.75), right=(1.5, 3.7), mood="o", look=(0.6, -0.3))
    p.shape(spline([(-1.05, 5.5), (-0.85, 6.15), (0, 6.5), (0.85, 6.15), (1.05, 5.5), (0, 5.62)]), "#FFD23F")
    p.shape(tube([(-1.25, 5.52), (0, 5.62), (1.25, 5.52)], 0.2), "#F0B400")
    belt(c, b2, 1.75)
    for dx, t in ((0.8, 4), (1.75, -6), (2.65, 6)):
        q = Art(c, (x + dx, 1.78), 0.62)
        news(q.sub(warp=lambda u, v: (1.15 * u + 0.25 * v, 0.36 * v)), 1.7, 2.2)
    for h in ((-1.35, 2.75), (1.5, 3.7)):
        p.dot(h, 0.4, GLOVE, INK, 1.2)
        p.shape(tube([(h[0] + (0.22 if h[0] < 0 else -0.15), h[1] + 0.18), (h[0] + (0.42 if h[0] < 0 else -0.32), h[1] + 0.3)], 0.62, soft=False), GLOVE, INK, 1.2)
    q = p.T((1.5, 3.7))[0]
    thing(Art(c, (q[0] + 0.12, q[1] - 1.45), 0.66), "boot", "rubber")
    p.dot((1.5, 3.7), 0.4, GLOVE, INK, 1.2)
    x = b3[0]
    a = Art(c, (x + 2.15, 0))
    a.shape([(-1.1, 5.45), (0.3, 5.02), (0.3, 5.62), (-1.1, 6.05)], "#9FB4CC", "#46505C", 1.3)
    mash(a, np.array(spline([(0.2, 5.1), (0.55, 5.0), (0.75, 4.3), (0.8, 3.75), (0.1, 3.7), (0.05, 4.4)])), seed=2)
    a.stroke([(-1.75, 3.55), (1.75, 3.55)], "#46505C", 3.4, soft=False)
    for u in np.arange(-1.65, 1.75, 0.2):
        a.stroke([(u, 3.42), (u + 0.1, 3.68)], "#46505C", 1.2, soft=False)
    for u, v, t in ((-1.3, 3.78, 15), (-0.75, 3.84, -30), (-0.35, 3.76, 50), (1.15, 3.8, -10), (1.45, 3.92, 35), (-1.0, 4.05, 70)):
        a.sub((u, v), 0.17, turn=t).shape([(-1, -0.6), (0.9, -0.8), (1.1, 0.5), (-0.6, 0.8)], "#F26B5E", "#8F261D", 1.1)
    for u, v in ((-0.5, 2.95), (0.05, 2.75), (0.55, 3.0), (0.3, 2.35), (0.95, 2.55)):
        drop(a, (u, v), 0.13, MASH, MASH_LINE)
    a.shape([(-1.5, 0.35), (1.5, 0.35), (1.7, 1.9), (-1.7, 1.9)], "#9FB4CC", "#46505C", 1.3)
    a.shape(box(-1.78, 1.8, 1.78, 2.0, 0.06), "#DCE5F0", "#46505C", 1.2)
