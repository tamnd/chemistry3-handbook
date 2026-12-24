"""O2, Chapter 13, fig:sug-coil. Four units joined by α bonds turn round, and four joined by β bonds go straight. The rings are tiles, seen from above."""

import numpy as np
from _o2_13 import ALPHA, BETA, GREY, heading, page, panel, polar, say, tile, tint

from chb.figlib import FULL, elements, figure

H = 3.3
R = 0.52


def unit(c, p, turn, colour, over=False):
    """A tile whose carbon 4 looks to turn + 180 and whose carbon 1 looks to turn, with the oxygen atom beside carbon 1 and the arm of carbon 6."""
    side = -1 if over else 1
    q = [np.asarray(p) + R * polar(turn + side * 60 * k) for k in range(6)]
    c.polygon(q, color=colour, width=1.4, fill=tint(colour, 0.8 if not over else 0.45))
    c.circle(q[1], 0.12, color="ink", width=0.4, fill=elements.colour("O"))
    c.segment(q[2], q[2] + 0.34 * polar(turn + side * 120), color=colour, width=1.4)
    return q


def link(c, p, q, colour, lift):
    """The oxygen atom of the bond between two tiles."""
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    m = (p + q) / 2 + lift * n
    c.path([p, m, q], color=colour, width=1.8)
    c.circle(m, 0.12, color="ink", width=0.4, fill=elements.colour("O"))


@figure("o2-13-alpha-coils-beta-straight", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, starch: four brown six-cornered tiles joined by oxygen atoms lie on an arc, and two dotted tiles show that after six the chain has gone round once. All tiles have the same face up. Below, cellulose: four blue tiles in a straight line. Every second tile is darker and has its small arm on the other side, because it is turned over.")
def coil(c):
    page(c, FULL, H)
    panel(c, 0.05, 2.75, 13.41, 8.3)
    panel(c, 0.05, 0.05, 13.41, 2.6)
    o, far = np.array([6.73, 5.45]), 1.85
    ends = []
    for k in range(6):
        way = 150 - 60 * k
        p, turn = o + far * polar(way), way - 90
        if k < 4:
            q = unit(c, p, turn, ALPHA)
        else:
            q = [p + R * polar(turn + 60 * j) for j in range(6)]
            c.polygon(q, color=GREY, width=1.0, dash="dotted")
        ends.append((q[3], q[0]))
    for k in range(3):
        link(c, ends[k][1], ends[k + 1][0], ALPHA, 0.1)
    heading(c, 0.35, 7.9, "starch, α bonds", ALPHA, "right")
    say(c, 0.35, 7.4, "each unit a little askew", pos="right")
    say(c, 13.1, 3.15, "after about six units: once round", GREY, "left")
    ends = []
    for k in range(4):
        q = unit(c, (7.3 + 1.62 * k, 1.3), 0, BETA, k % 2 == 1)
        ends.append((q[3], q[0]))
    for k in range(3):
        link(c, ends[k][1], ends[k + 1][0], BETA, 0.0)
    for p, d in ((ends[0][0], -1), (ends[3][1], 1)):
        c.segment(p, p + (0.55 * d, 0), color=BETA, width=1.6, dash="dotted")
    heading(c, 0.35, 2.2, "cellulose, β bonds", BETA, "right")
    say(c, 0.35, 1.7, "every second unit turned over", pos="right")
    say(c, 0.35, 0.4, "straight on", GREY, "right")
