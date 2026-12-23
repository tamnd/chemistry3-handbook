"""P4, Chapter 14, fig:osc-pendulum. A pendulum runs through its lowest place, a mixture stops there."""

import math

from _p4_14 import BACK, FORMED, FORWARD, FULL, GREY, frame, lines, page, tint

from chb.figlib import figure


@figure("p4-14-pendulum-is-another-thing", size=(FULL, 2.35), kind="drawing",
        alt="Left, a pendulum at three places: high on the left, lowest in the middle with an arrow that goes on, high on the right. Right, a valley "
            "of the Gibbs energy against the part that has reacted: two balls, one on each side, run down to the lowest place and stop there.")
def two(c):
    page(c, FULL, 2.35)
    top, l = (3.1, 5.3), 3.4
    c.segment((2.2, 5.3), (4.0, 5.3), width=1.6)
    for a, k in ((-38, 0.75), (0, 0.0), (38, 0.75)):
        q = (top[0] + l * math.sin(math.radians(a)), top[1] - l * math.cos(math.radians(a)))
        c.segment(top, q, color="muted" if k else "ink", width=0.8)
        c.circle(q, 0.24, width=0.9, color=GREY, fill=tint(GREY, 0.8 if k else 0.3))
    c.path([(top[0] + (l + 0.45) * math.sin(math.radians(a)), top[1] - (l + 0.45) * math.cos(math.radians(a))) for a in range(-34, 36, 2)],
           color=BACK, width=1.3, arrow="->")
    lines(c, 3.1, 0.85, "it is fastest at the lowest place", "and runs through it", pos="center", step=0.45)
    f = frame(c, (0, 1), (0, 1), (7.4, 1.7, 13.0, 5.1))
    f.axes("\\text{part that has reacted}", "G", "", "", xticks=(), yticks=(), over=0.2)
    g = lambda x: 0.12 + 2.6 * (x - 0.55) ** 2
    f.curve(g, 0.02, 0.98, color=FORWARD)
    for x, d in ((0.14, 1), (0.93, -1)):
        q = f(x, g(x))
        c.circle((q[0] + 0.14 * d, q[1] + 0.16), 0.2, width=0.9, color=FORMED, fill=tint(FORMED, 0.6))
        c.path([f(x + d * s, g(x + d * s) + 0.13) for s in (0.09, 0.14, 0.19, 0.24)], color=BACK, width=1.3, arrow="->")
    q = f(0.55, 0.12)
    c.circle((q[0], q[1] + 0.2), 0.2, width=0.9, color=FORMED, fill=tint(FORMED, 0.2))
    lines(c, 10.2, 0.85, "its drive is zero at the lowest place,", "and it stops there", pos="center", step=0.45)
