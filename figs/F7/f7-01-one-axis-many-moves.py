"""F7, Chapter 1, fig:kal-six-turns. The six turns of an axis of order 6 on a clock, each with its shortest name."""

from math import gcd

from _f7 import SAME, TURN, around, mark, page
from _f7_01 import polar, star

from chb.figlib import WIDE, figure


@figure("f7-01-one-axis-many-moves", size=(WIDE, 2.8), kind="drawing",
        alt="A star with six arms in the middle of a clock. At its six arms stand, against the clock from the top: E, C6 at 60 degrees, C3 at 120, C2 at 180, C3 twice at 240, C6 five times at 300. A sign beside each name shows its order.")
def clock(c):
    page(c, WIDE, 2.8)
    at = (WIDE * 1.27, 3.5)
    star(c, at, 1.35, 6, half=0.1)
    mark(c, at, 6, 0.2)
    for k in range(6):
        n = 6 // gcd(6, k) if k else 1
        power = k * n // 6 if k else 1
        name = "E" if not k else f"C_{n}" + (f"^{power}" if power > 1 else "")
        x, y = polar(2.35, 90 + 60 * k, at)
        wide = 0.65 if k % 3 else 0
        x += -wide if 0 < k < 3 else wide if k > 3 else 0
        if k:
            mark(c, (x - 0.45, y), n, 0.17)
            c.label((x + 0.25, y), name, pos="center", color=TURN)
            c.label((x + 1.2 if k > 3 else x - 1.3 if k < 3 else x + 1.2, y), f"{60 * k}^\\circ", pos="center", color="mutedtext")
        else:
            c.label((x, y), name, pos="center", color=SAME)
    around(c, at, 1.65, 96, 48)
