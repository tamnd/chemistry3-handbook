"""F7, Chapter 1, fig:kal-error-left-right. A windmill and a sign with three arrows: three moves each, and no mirror."""

import math

from _f7 import MIRROR, TURN, mark, page
from _f7_01 import DARK, cross, flat, polar, windmill

from chb.figlib import WIDE, figure


@figure("f7-01-error-left-equals-right", size=(WIDE, 2.1), kind="drawing",
        alt="Left, a windmill with three bent blades. Right, three thick bent arrows that run round in a ring, one after the other. An orange broken line goes down the middle of each, with a red cross: it is no mirror. A small blue triangle stands in the middle, and under each stand the words three moves.")
def left(c):
    page(c, WIDE, 2.1)
    for k, x in enumerate((2.9, 7.9)):
        at = (x, 2.85)
        c.segment((x, 1.15), (x, 5.05), color=MIRROR, width=1.0, dash="dashed")
        if k == 0:
            windmill(c, at, 1.65)
        else:
            for j in range(3):
                t = [math.radians(100 + 82 * s / 14) for s in range(15)]
                body = [(1.35 * math.cos(a), 1.35 * math.sin(a)) for a in t] + [(1.0 * math.cos(a), 1.0 * math.sin(a)) for a in t[::-1]]
                body[15:15] = [polar(1.6, 182), polar(1.175, 210), polar(0.75, 182)]
                c.path(flat(body, at, 1, 120 * j), closed=True, color=DARK, fill="#C9D6EA", width=1.0)
        mark(c, at, 3, 0.2)
        cross(c, (x + 0.35, 4.95))
        c.text((x, 0.45), "3 moves", color=TURN)
