"""F7, Chapter 2, fig:knd-lab-folds. The half sheets with their lines, and the packets for two to six arms."""

import math

from _f7 import MIRROR, page
from _f7_01 import PAPER, SHADE, polar

from chb.figlib import FULL, figure


@figure("f7-02-lab-snowflake-folds", size=(FULL, 2.4), kind="drawing",
        alt="Five half circles of paper, divided by broken lines into 2, 3, 4, 5 and 6 equal parts. Under each one the packet that comes out, a sector with its point at the bottom, with the angles 90, 60, 45, 36 and 30 degrees.")
def folds(c):
    page(c, FULL, 2.4)
    for k, n in enumerate((2, 3, 4, 5, 6)):
        x, y, r, a = 1.35 + 2.69 * k, 4.1, 1.15, 180 / n
        c.path([(x - r, y), *[polar(r, t, (x, y)) for t in range(0, 181, 5)]], closed=True, color="ink", fill=PAPER, width=1.2)
        for j in range(1, n):
            c.segment((x, y), polar(r, a * j, (x, y)), color=MIRROR, width=1.2, dash="dashed")
        c.arrow((x, 3.9), (x, 3.3), color="muted", width=1.1)
        foot, big = (x, 1.35), 1.6
        rim = [polar(big, 90 - a / 2 + a * j / 12, foot) for j in range(13)]
        for shift in (0.1, 0.05):                                                 # the layers of the packet
            c.path([(foot[0] + shift, foot[1] + shift), *[(p[0] + shift, p[1] + shift) for p in rim]], closed=True, color="muted", fill="white", width=0.7)
        c.path([foot, *rim], closed=True, color="ink", fill=SHADE, width=1.2)
        assert math.isclose(n * a, 180)
        c.label((x, 1.35 + 1.02), rf"{a:g}^\circ", pos="center")
        c.text((x, 0.75), f"{n} arms", size="footnotesize")
        if k:
            c.segment((x - 1.345, 0.4), (x - 1.345, 5.6), color="light", width=0.7)
