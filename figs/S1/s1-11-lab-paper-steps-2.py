"""S1, Chapter 11, fig:new-lab-steps-2. Steps 5 to 8 of the lab. The grandfather lifts the sieve and turns it over, and Sam presses."""

import math

import numpy as np
from _s1 import CM, INK, Art, bowl, box, drop, hand, oval, page, strip, tube
from _s1_06 import room
from _s1_11 import arrow, mash

from chb.figlib import FULL, figure

COLOURS = "real"
BLUE, BLUE_LINE = "#CFE0F5", "#3D66A8"


def flat_sieve(a, wet=True, over=False):
    """A flat round sieve of plastic, 2.4 units wide, seen from the side, with its handle on the right."""
    k = -1 if over else 1
    a.shape(tube([(1.15, 0.0), (2.3, 0.18)], 0.2), BLUE, BLUE_LINE, 1.2)
    a.shape(np.array([(-1.2, 0.12 * k), (1.2, 0.12 * k), (1.08, -0.26 * k), (-1.08, -0.26 * k)]), BLUE, BLUE_LINE, 1.3)
    for x in np.arange(-0.96, 1.0, 0.16):
        a.stroke([(x, -0.24 * k), (1.05 * x, 0.1 * k)], BLUE_LINE, 0.7, soft=False)
    if wet:
        mash(a, np.array([*oval((0, 0.12), 1.12, 0.2)]), step=0.13)


def cloth(a, w, y=0.0, h=0.15, fill="#F4A9A0", line="#A5463C"):
    a.shape(box(-w, y - h, w, y, 0.07), fill, line, 1.1)
    for x in np.arange(-w + 0.25, w - 0.1, 0.3):
        a.stroke([(x, y - h), (x, y)], "#FFFFFF", 1.2, soft=False)


def sheet(a, w=0.85, h=0.13):
    mash(a, np.array([(-w, 0), (w, 0), (w - 0.04, h), (0.4 * w, h + 0.03), (-0.3 * w, h - 0.01), (-w + 0.05, h)]), step=0.09)


@figure("s1-11-lab-paper-steps-2", size=(FULL, 3.52), kind="apparatus",
        alt="Four numbered pictures. Five: the grandfather lifts a flat sieve with grey mash out of the bowl, and drops fall. Six: he holds the sieve upside down over a towel, and the wet sheet falls onto it. Seven: a second towel "
            "lies on the sheet, and Sam presses with two flat hands. Eight: the grey sheet lies on a towel on a worktop, and over it an arrow goes from the sun past a moon to the sun again.")
def lab_paper_steps_2(c):
    page(c, FULL, 3.52)
    boxes = strip(c, 2, FULL, 1.76, y0=1.76 * CM, first=5) + strip(c, 2, FULL, 1.76, first=7)
    m, g, x, y = room(c, boxes[0], right=(-2.2, 4.35), look=((1, -0.2), (-1, -0.6)))        # 5: lift
    bowl(Art(c, (x - 0.1, y), 0.92), 0.5)
    e = g.T((-2.2, 4.35))[0]
    q = Art(c, (e[0] - 1.62, e[1] - 0.12), 0.78)
    for dx, dy in ((-0.6, -0.55), (-0.15, -0.75), (0.3, -0.5), (0.65, -0.8)):
        drop(q, (dx, dy), 0.1)
    flat_sieve(q)
    hand(g, "grandfather", (-2.2, 4.35))
    m, g, x, y = room(c, boxes[1], right=(-2.0, 3.9), look=((1, -0.4), (-1, -0.8)))         # 6: turn over
    sheet(Art(c, (x - 0.1, y + 0.01)))
    e = g.T((-2.0, 3.9))[0]
    q = Art(c, (e[0] - 1.72, e[1] - 0.1), 0.78)
    flat_sieve(q, wet=False, over=True)
    arrow(Art(c), [(x - 0.1, y + 1.0), (x - 0.1, y + 0.32)], 3.0, 0.2)
    hand(g, "grandfather", (-2.0, 3.9))
    m, g, x, y = room(c, boxes[2], left=(3.05, 3.85), first=(2.4, 3.85), look=((1, -1.0), (-1, -0.8)))    # 7: press
    sheet(Art(c, (x - 0.05, y + 0.01)))
    cloth(Art(c, (x, y + 0.29)), 1.38, fill="#A9C7EC", line="#3D66A8")
    for h in ((2.4, 3.85), (3.05, 3.85)):
        p = m.T(h)[0]
        Art(c).shape(oval((p[0] + 0.04, y + 0.37), 0.19, 0.085), "#B97D54", INK, 1.1)
    b = boxes[3]                                                                            # 8: one day
    a, x, y = Art(c), b[0], b[1]
    a.shape([(x + 0.4, y + 1.0), (b[2] - 0.4, y + 1.0), (b[2] - 0.7, y + 1.75), (x + 0.7, y + 1.75)], "#E9BE8A", "#9A6A3A", 1.2)
    a.shape(box(x + 0.4, y + 0.35, b[2] - 0.4, y + 1.0, 0.04), "#D2A067", "#9A6A3A", 1.2)
    q = Art(c, (x + 3.25, y + 1.38))
    q.shape([(-1.75, -0.24), (1.75, -0.24), (1.55, 0.3), (-1.55, 0.3)], "#F4A9A0", "#A5463C", 1.2)
    mash(q, np.array([(-1.15, -0.13), (-0.3, -0.16), (0.5, -0.12), (1.15, -0.15), (1.0, 0.2), (0.2, 0.22), (-0.6, 0.19), (-1.02, 0.22)]), step=0.12)
    for u in (1.35, 5.2):
        s = Art(c, (x + u, y + 2.7), 0.32)
        for k in range(8):
            g8 = 2 * math.pi * k / 8
            s.stroke([(1.3 * math.cos(g8), 1.3 * math.sin(g8)), (1.75 * math.cos(g8), 1.75 * math.sin(g8))], "#D98E04", 2.4, soft=False)
        s.dot((0, 0), 1.0, "#FFD23F", "#D98E04", 1.4)
    s = Art(c, (x + 3.25, y + 3.0), 0.48)
    s.shape(np.array([*[(math.cos(t), math.sin(t)) for t in np.linspace(0.35 * math.pi, 1.65 * math.pi, 26)],
                      *[(0.62 + 0.906 * math.cos(t), 0.906 * math.sin(t)) for t in np.linspace(1.441 * math.pi, 0.559 * math.pi, 22)]]), "#C9D6EE", "#3D66A8", 1.4)
    arrow(a, [(x + 1.95, y + 2.75), (x + 2.6, y + 2.8)], 2.6, 0.2)
    arrow(a, [(x + 3.85, y + 2.8), (x + 4.5, y + 2.75)], 2.6, 0.2)
