"""P1, Chapter 1, fig:ato-boxes-and-oranges. The same spheres in square rows and in the hollows of the row below."""

import math

from _p1_01 import COPPER, MARK, edge

from chb.figlib import FULL, figure, tint

D = 1.0                                                   # the width of a sphere
CLOSE = 255.6                                             # pm, Swanson and Tatge 1953
assert round(CLOSE / 2 ** (1 / 6)) == 228 == round(edge("Cu"))   # the room of a sphere in close packing is d^3 / sqrt 2


@figure("p1-01-boxes-and-oranges", size=(FULL, 2.4), panels=2, kind="crystal",
        alt="Left, sixteen circles in square rows, each in its own square, with a gap between every four. Right, sixteen "
            "circles of the same size where each row lies in the hollows of the row below. The heap on the right is lower.")
def boxes_and_oranges(a, b):
    low = 3 * D * math.sqrt(3) / 2 + D
    for c in (a, b):
        c.view(-0.7, 5.6, -0.15, 4.3)
        c.segment((-0.5, 0), (5.2, 0), width=1.0)
    for i in range(4):
        for j in range(4):
            a.path([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], closed=True, color="muted", width=0.5)
            a.circle((i + 0.5, j + 0.5), 0.5, fill=tint(COPPER, 0.35), color=COPPER, width=0.8)
            b.circle((i + 0.5 + 0.5 * (j % 2), 0.5 + j * math.sqrt(3) / 2), 0.5, fill=tint(COPPER, 0.35), color=COPPER, width=0.8)
    b.segment((-0.5, 4), (5.2, 4), color="muted", dash="dashed", width=0.8)
    b.arrow((4.95, 4), (4.95, low), color=MARK, width=1.2)
    b.segment((3.6, low), (5.2, low), color=MARK, width=0.8)
    a.caption = "like boxes in a store"
    b.caption = "like oranges on a stall"
