"""F2, Chapter 8, fig:dis-last-millimetre. The border comes down to the tap: run, stop, too late. In centimetres, seen from near."""

from _f2_04_glass import eye
from _f2_08 import GOOD, PUSH, STEEL, tint
from _f2_08_funnel import OIL, WET, cut

from chb.figlib import FULL, figure

WALL = [(0.3, -2.6), (0.3, 1.0), (0.55, 1.7), (1.35, 3.8)]


@figure("f2-08-last-millimetre", size=(FULL, 2.2), panels=3, kind="apparatus",
        alt="The lowest part of a separating funnel three times. First the border between the layers is 2 centimetres above the open tap. Then it is at the tap, the tap is shut, and an eye looks at it from "
            "the side. In the third picture the upper layer is already in the stem.")
def last(*cs):
    shape = [*WALL, *[(-r, z) for r, z in reversed(WALL)]]
    for k, (c, name, border) in enumerate(zip(cs, ("run slowly", "shut", "too late"), (2.3, 0.4, -1.5), strict=True)):
        c.view(-2.9, 3.4, -3.1, 4.2)
        c.caption = name
        c.path(cut(shape, 3.5), closed=True, color=None, fill=OIL)
        c.path(cut(shape, border), closed=True, color=None, fill=WET)
        half = 0.3 if border < 1 else 0.55 + 0.8 * (border - 1.7) / 2.1
        c.segment((-half, border), (half, border), color="ink", width=1.0)
        for s in (-1, 1):
            c.path([(s * r, z) for r, z in WALL], width=1.2)
        c.path([(-0.62, -0.3), (0.62, -0.3), (0.62, 0.3), (-0.62, 0.3)], closed=True, color=STEEL, width=0.9)
        if k == 1:
            c.path([(-1.3, -0.13), (1.3, -0.13), (1.3, 0.13), (-1.3, 0.13)], closed=True, fill=PUSH, width=0.7)
            eye(c, (2.6, 0.4), 180, 0.55)
            c.helper((0.35, 0.4), (2.0, 0.4))
        else:
            c.path([(0.75, -0.8), (1.0, -0.8), (1.0, 0.8), (0.75, 0.8)], closed=True, fill=GOOD, width=0.7)
            c.arrow((0, -2.65), (0, -3.1), color=tint(STEEL, 0.1), width=1.2)
