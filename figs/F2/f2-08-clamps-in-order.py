"""F2, Chapter 8, fig:dis-clamps-in-order. A second clamp that sits too low pulls the joint open."""

import math

from _f2_08 import PUSH, STEEL, grip, note, number, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def joint_view(c, angle, gap):
    """Head and condenser near their joint. angle is the slope of the condenser, gap opens the joint."""
    c.view(-4.4, 17.0, -7.4, 6.4)
    a = math.radians(18)
    d = (math.cos(a), -math.sin(a))
    e = (math.cos(math.radians(angle)), -math.sin(math.radians(angle)))
    c.path([(-0.9, -5.2), (-0.9, 6.0), (0.9, 6.0), (0.9, -5.2)], closed=True, color=None, fill="white")
    head = ch.glass.tube((0.9, 0.0 - 0.9 * math.tan(a)), (0.9 + 3.8 * d[0], -0.9 * math.tan(a) + 3.8 * d[1]), 0.6)
    c.path([(-0.9, -5.2), (-0.9, 6.0)], width=1.0)
    c.path([(0.9, 6.0), (0.9, head[0][1]), head[1]], width=1.0)
    c.path([(0.9, -5.2), (0.9, head[3][1]), head[2]], width=1.0)
    start = (0.9 + 2.6 * d[0] + gap * e[0], -0.9 * math.tan(a) + 2.6 * d[1] + gap * e[1])
    sock = ch.glass.tube(start, (start[0] + 2.2 * e[0], start[1] + 2.2 * e[1]), 0.85)
    c.path([sock[0], sock[1]], width=1.0)
    c.path([sock[3], sock[2]], width=1.0)
    q = (start[0] + 2.2 * e[0], start[1] + 2.2 * e[1])
    far = (q[0] + 8.4 * e[0], q[1] + 8.4 * e[1])
    c.path(ch.glass.tube((q[0] + 0.5 * e[0], q[1] + 0.5 * e[1]), far, 1.35), closed=True, fill=tint("accent", 0.86), width=1.0)
    c.path(ch.glass.tube(q, far, 0.55), closed=True, fill="white", width=0.9)
    m = (q[0] + 4.6 * e[0], q[1] + 4.6 * e[1])
    return m, head


@figure("f2-08-clamps-in-order", size=(FULL, 2.2), panels=2, kind="apparatus",
        alt="Two views of the joint between a still head and a condenser. In the first the clamp holds the condenser in the line of the joint, and the joint is closed. "
            "In the second the clamp sits too low, the condenser hangs at a steeper angle, and a gap opens at the upper side of the joint, where vapour comes out.")
def clamps(a, b):
    for c, angle, gap, words in ((a, 18, 0.0, "the clamp waits for the glass"), (b, 27, 0.55, "the glass bends to the clamp")):
        c.caption = words
        m, head = joint_view(c, angle, gap)
        c.segment((m[0], -6.0), (m[0], 4.6), color=tint(STEEL, 0.2), width=2.4)
        grip(c, (0, -4.0), w=2.8)
        grip(c, m, w=0.9, h=3.6, angle=-angle)
        c.segment((-4.4, -4.0), (-1.4, -4.0), color=STEEL, width=1.8)
        number(c, (-3.0, -2.4), 1, r=0.62)
        number(c, (m[0] + 1.6, m[1] + 2.0), 2, r=0.62)
    for x, y in ((3.9, 0.9), (4.6, 1.0), (4.2, 1.9)):
        b.arrow((x - 0.2, y - 1.2), (x + 0.2, y + 0.5), color=PUSH, width=1.0)
    note(b, (5.6, 3.4), "vapour", (4.6, 2.0), color=PUSH)
