"""S1, Chapter 11, fig:new-lab-steps-1. Steps 1 to 4 of the lab. The grandfather is in each picture and pours the water. Sam has both feet on the floor."""

import math

import numpy as np
from _s1 import CM, INK, WATER, WATER_EDGE, Art, bowl, box, hand, jug, oval, page, strip, tube
from _s1_06 import room
from _s1_11 import mash, news, scraps

from chb.figlib import FULL, figure

COLOURS = "real"


def clock(a, r=0.8):
    """A clock at three, with an arrow once round its face: one hour."""
    a.dot((0, 0), r, "#FFFFFF", INK, 1.8)
    for k in range(12):
        g = math.radians(30 * k)
        a.stroke([(0.82 * r * math.sin(g), 0.82 * r * math.cos(g)), (0.93 * r * math.sin(g), 0.93 * r * math.cos(g))], INK, 1.4, soft=False)
    a.stroke([(0, 0), (0, 0.72 * r)], INK, 2.0, soft=False)
    a.stroke([(0, 0), (0.45 * r, 0)], INK, 3.0, soft=False)
    q = [(1.28 * r * math.sin(g), 1.28 * r * math.cos(g)) for g in np.radians(np.linspace(14, 340, 40))]
    a.stroke(q, "#C2562E", 3.4, soft=False)
    g = math.radians(352)
    a.shape(np.array([(1.28 * r * math.sin(g), 1.28 * r * math.cos(g)), (q[-1][0] - 0.02, q[-1][1] + 0.22), (q[-1][0] - 0.1, q[-1][1] - 0.2)]) + (0.1, 0), "#C2562E", None)


@figure("s1-11-lab-paper-steps-1", size=(FULL, 3.52), kind="apparatus",
        alt="Four numbered pictures. One: Sam tears a page of a newspaper at a table, small pieces lie there, and the grandfather looks on. Two: the grandfather pours water from a jug into a yellow bowl, and Sam holds pieces "
            "over it. Three: the bowl stands at the back of a worktop with a towel over it, and an arrow goes once round a clock. Four: Sam stirs grey mash with a large wooden spoon, and the grandfather holds the bowl.")
def lab_paper_steps_1(c):
    page(c, FULL, 3.52)
    boxes = strip(c, 2, FULL, 1.76, y0=1.76 * CM, first=1) + strip(c, 2, FULL, 1.76, first=3)
    m, _, x, y = room(c, boxes[0], left=(1.75, 3.35), first=(0.55, 3.3))                    # 1: tear
    p = m.T([(0.55, 3.3), (1.75, 3.35)])
    news(Art(c, p[0] + (0.0, -0.4), 0.4, turn=10), 1.3, 1.9, small=True)
    news(Art(c, p[1] + (0.02, -0.42), 0.4, turn=-14), 1.3, 1.9, small=True)
    scraps(Art(c, (x + 0.1, y + 0.05), 0.85))
    hand(m, "sam", (0.55, 3.3))
    hand(m, "sam", (1.75, 3.35))
    m, g, x, y = room(c, boxes[1], left=(2.4, 4.75), right=(-2.6, 4.7))                    # 2: pour
    bowl(Art(c, (x - 0.1, y), 0.92), 0.55)
    scraps(Art(c, (x - 0.1, y + 0.48), 0.62), ((-0.8, 0.0, 10), (-0.35, 0.08, -30), (0.15, 0.0, 40), (0.6, 0.06, 5)), 0.3)
    Art(c).shape(tube([(x + 0.2, y + 1.55), (x + 0.14, y + 1.3), (x + 0.12, y + 0.62)], 0.13, 0.1), WATER, WATER_EDGE, 0.8)
    jug(Art(c, (x + 1.0, y + 1.42), 0.4, turn=62, flip=True))
    hand(g, "grandfather", (-2.6, 4.7))
    e = m.T((2.4, 4.75))[0]
    scraps(Art(c, (e[0] + 0.12, e[1] - 0.12), 0.7), ((0.0, 0.0, 20), (0.25, -0.2, -40)), 0.3)
    hand(m, "sam", (2.4, 4.75))
    b = boxes[2]                                                                            # 3: wait for one hour
    a, x, y = Art(c), b[0], b[1]
    a.shape([(x + 0.4, y + 1.05), (b[2] - 0.4, y + 1.05), (b[2] - 0.7, y + 1.75), (x + 0.7, y + 1.75)], "#E9BE8A", "#9A6A3A", 1.2)
    a.shape(box(x + 0.4, y + 0.35, b[2] - 0.4, y + 1.05, 0.04), "#D2A067", "#9A6A3A", 1.2)
    q = Art(c, (x + 2.1, y + 1.5), 0.95)
    bowl(q)
    q.shape(np.array([*oval((0, 1.02), 1.42, 0.3)[:21], (-1.45, 0.62), (-1.15, 0.78), (-0.7, 0.55), (-0.2, 0.7), (0.3, 0.52), (0.8, 0.74), (1.2, 0.55), (1.45, 0.7)]), "#F4A9A0", "#A5463C", 1.2)
    clock(Art(c, (x + 4.75, y + 2.85), 1.0), 0.85)
    m, g, x, y = room(c, boxes[3], left=(2.35, 5.3), right=(-2.5, 3.1))                 # 4: stir
    q = Art(c, (x - 0.05, y), 0.76)
    e = m.T((2.35, 5.3))[0]
    d = np.array([x + 0.1, y + 0.72]) - e
    n = np.linalg.norm(d)
    bowl(q)
    mash(q, oval((0, 0.98), 1.12, 0.19), step=0.13)
    s = Art(c, tuple(e - 0.12 * d), 0.42, turn=math.degrees(math.atan2(d[1], d[0])) - 90)
    s.made(tube([(0, 0.0), (0, 1.12 * n / 0.42)], 0.34, 0.3), "wood", 90)
    mash(q, np.array([(-0.12, 0.85), (0.4, 0.84), (0.42, 1.0), (-0.05, 0.98)]), step=0.12)
    hand(m, "sam", (2.35, 5.3))
    hand(g, "grandfather", (-2.5, 3.1))
