"""F1, Chapter 8, fig:vec-law-of-cosines. A triangle without a right angle, cut into two that have one."""

import math

from _f1_08 import FIRST, SECOND, SUM

from chb.figlib import WIDE, figure


@figure("f1-08-law-of-cosines", size=(WIDE, 2.2), kind="drawing",
        alt="A triangle with the sides a at the bottom, b on the left and d on the right. The angle between a and b is theta. A dashed "
            "line falls from the top onto a and has the length b sine theta. It cuts a into b cosine theta and a minus b cosine theta.")
def law_of_cosines(c):
    c.fixed = 1.0
    a, b, t = 8.0, 4.6, math.radians(52)
    foot, top = b * math.cos(t), (b * math.cos(t), b * math.sin(t))
    c.segment((0, 0), (a, 0), color=FIRST, width=1.8)
    c.segment((0, 0), top, color=SECOND, width=1.8)
    c.segment(top, (a, 0), color=SUM, width=1.8)
    c.segment(top, (foot, 0), color="muted", width=1.0, dash="dashed")
    c.right_angle((foot, 0), (a, 0), top)
    c.angle((0, 0), (a, 0), top, r"\theta", r=18)
    c.label((foot / 2, 1.05 * top[1] / 2), "b", pos="above left", gap=3, color=SECOND)
    c.label(((foot + a) / 2, top[1] / 2), "d", pos="above right", gap=3, color=SUM)
    c.label((foot, top[1] * 0.45), r"b\sin\theta", pos="right", gap=4)
    y = -0.35
    c.arrow((0, y), (foot, y), both=True, color="muted", width=0.8)
    c.arrow((foot, y), (a, y), both=True, color="muted", width=0.8)
    c.label((foot / 2, y), r"b\cos\theta", pos="below", gap=3)
    c.label(((foot + a) / 2, y), r"a - b\cos\theta", pos="below", gap=3)
