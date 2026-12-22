"""F3, Chapter 9, fig:fit-constant-far-away. The line of the clock with its band, and the constant at zero with its bar."""

import math

from _f3_09 import HAND, HAND_X, HAND_Y, LINE, dots, frame, near, straight, tint

from chb.figlib import WIDE, figure


def u_line(x):
    """The uncertainty of the height of the line at x."""
    return HAND.u * math.sqrt(1 / 5 + (x - HAND.xm) ** 2 / HAND.sxx)


assert near(u_line(0), HAND.ua, 6) and near(u_line(HAND.xm), 3.9, 1) and near(u_line(0), 8.9, 1)


@figure("f3-09-constant-far-away", size=(WIDE, 2.7), kind="graph",
        alt="The five points of the clock with their best line and a shaded band around it. The band is narrow at the mean of "
            "x, 3.9 to each side, and gets wider away from it. At x = 0 the line has the height minus 7.3, with a bar from "
            "minus 16 to plus 2. The point zero, zero lies inside the bar.")
def constant_far_away(c):
    f = frame(c, (0, 185), (-40, 260), (0, 0, 9.0, 5.6), x="x", y="y", xticks=(40, 80, 120, 160), yticks=(0, 50, 100, 150, 200, 250), xat=0)
    xs = [185 * k / 60 for k in range(61)]
    c.polygon([f(x, HAND.at(x) + u_line(x)) for x in xs] + [f(x, HAND.at(x) - u_line(x)) for x in reversed(xs)], fill=tint(LINE, 0.75),
              color=tint(LINE, 0.75), width=0.2)
    straight(f, HAND.a, HAND.b, 0, 183)
    dots(f, HAND_X, HAND_Y)
    f.errorbars([0], [HAND.a], yerr=HAND.ua, color=LINE, r=2.4, cap=6)
    c.label(f(14, -34), r"A = -7.3 \pm 8.9", pos="right", color=LINE, gap=2)
