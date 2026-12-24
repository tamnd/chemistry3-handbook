"""F7, Chapter 3, fig:fbd-one-move. An arrow on boron trifluoride before and after a turn by 120 degrees."""

import math

from _f7 import TURN, around
from _f7_03 import RED, page

from chb.figlib import FULL, elements, figure


@figure("f7-03-arrow-under-one-move", size=(FULL, 1.9), kind="drawing",
        alt="Three pictures of flat boron trifluoride from the top. First: a red arrow points from boron to the upper fluorine atom. A bent blue arrow says turn by 120 degrees. Second: the molecule looks the same, but the red arrow points to the fluorine atom at the lower left, and a grey ghost shows where it was. Third: the only arrow that stays is a dot of length zero on the boron atom.")
def turned(c):
    page(c, FULL, 1.9)
    r = 1.25
    for k, x in enumerate((2.0, 6.9, 11.6)):
        at = (x, 2.45)
        for a in (90, 210, 330):
            end = (at[0] + r * math.cos(math.radians(a)), at[1] + r * math.sin(math.radians(a)))
            c.segment(at, end, color="ink", width=1.6)
            elements.atom(c, end, "F", 0.3)
        elements.atom(c, at, "B", 0.3)
        beside = lambda a, d, at=at: (at[0] + d * math.cos(math.radians(a)) + 0.42 * math.cos(math.radians(a - 90)), at[1] + d * math.sin(math.radians(a)) + 0.42 * math.sin(math.radians(a - 90)))
        if k == 1:
            c.arrow(beside(90, 0.15), beside(90, 1.5), color="muted", width=1.6, dash="dashed")
        if k < 2:
            a = 90 if k == 0 else 210
            c.arrow(beside(a, 0.15), beside(a, 1.5), color=RED, width=2.4)
        else:
            c.circle((at[0] + 0.42, at[1] + 0.42), 0.09, fill=RED, color=None)
        c.text((x, 0.35), ("before", "after: the arrow moved", "length zero: it stays")[k], size="small")
    around(c, (4.45, 2.35), 0.55, 30, 120, TURN, 1.8)
    c.label((4.45, 3.35), r"120^\circ", pos="center", color=TURN)
