"""P1, Chapter 1, fig:ato-graphite. Graphite under the needle: photos/graphite-stm beside the atoms on the same scale."""

import math

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, photo, tint

WIDTH = 6.3                                            # cm
POINTS, BAR = 457, 92                                  # the width of the picture, and its bar of 0.5 nm, in picture points
NM = WIDTH / (POINTS / BAR * 0.5)                      # cm for one nm
A, TURN = 0.2464, 24                                   # nm, and the angle of one row in the picture in degrees
assert f"{A / math.sqrt(3):.3f}" == "0.142"


@figure("p1-01-graphite-stm", size=(FULL, 2.65), kind="photograph",
        alt="Left, a grey picture with bright spots in slanting rows, all at the same distance, and a bar of 0.5 nm. Right, "
            "on the same scale and in the same direction, a net of six-rings in black over a net in grey. Every second "
            "atom of the black net has an orange disc, and the discs form the same rows as the spots.")
def graphite(c):
    p = photo.show(c, photo.read("photos/graphite-stm"), width=WIDTH, bar=False, credit=False)
    high = p.photo.height * WIDTH / POINTS
    x0, a = 7.0, A * NM
    one = (a * math.cos(math.radians(TURN)), a * math.sin(math.radians(TURN)))
    two = (a * math.cos(math.radians(TURN + 60)), a * math.sin(math.radians(TURN + 60)))
    third = ((one[0] + two[0]) / 3, (one[1] + two[1]) / 3)
    m = (x0 + WIDTH / 2, -high / 2)

    def site(i, j, k):
        return (m[0] + i * one[0] + j * two[0] + k * third[0], m[1] + i * one[1] + j * two[1] + k * third[1])

    def inside(q):
        return x0 + 0.16 < q[0] < x0 + WIDTH - 0.16 and -high + 0.16 < q[1] < -0.16

    net = [(i, j) for i in range(-14, 15) for j in range(-14, 15)]
    bond = math.hypot(*third)
    for first, second, color, r in ((0, 2, tint("ink", 0.62), 0.045), (0, 1, "black", 0.055)):
        ups = [q for i, j in net if inside(q := site(i, j, first))]
        downs = [q for i, j in net if inside(q := site(i, j, second))]
        if second == 1:
            for q in downs:
                c.circle(q, 0.15, fill=tint(GRAIN, 0.3), color=None)
        for q in ups:
            for s in downs:
                if abs(math.dist(q, s) - bond) < 1e-6:
                    c.segment(q, s, color=color, width=0.7)
        for q in ups + downs:
            c.circle(q, r, fill=color, color=None)
    c.path([(x0, -high), (x0 + WIDTH, -high), (x0 + WIDTH, 0), (x0, 0)], closed=True, width=0.6)
    for x, d, words in ((x0, a, "0.246 nm"), (x0 + 3.2, bond, "0.142 nm")):
        y = -high - 0.38
        c.segment((x + 0.15, y), (x + 0.15 + d, y), color=MARK, width=0.8)
        for u in (x + 0.15, x + 0.15 + d):
            c.segment((u, y - 0.12), (u, y + 0.12), color=MARK, width=0.8)
        c.text((x + 0.2 + d, y), words, pos="right", color=MARK)
