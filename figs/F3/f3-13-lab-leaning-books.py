"""F3, Chapter 13, fig:con-lab-leaning-books. The books of the simulated run: upright they give the width, and leaning they give 0.3 mm too much.

The lean is drawn larger than it is. Each book stands on its lower outer edge and touches the ball, and the distance is read above the ball,
as in f3-13-lab-clay-balls.
"""

import math

from _f3_13 import FIXED, OTHER, tint
from _f3_13d import LEAN

from chb.figlib import FULL, figure

CLAY = "#B98A62"
R, THICK, TALL, READ_AT = 1.0, 0.75, 3.5, 2.55
assert LEAN == 0.3


def book(x0, lean, side):
    """The four corners of a book that touches the ball round (x0, R). `side` is 1 for the right one, `lean` the angle outwards."""
    s, k = math.sin(lean), math.cos(lean)
    touch = (R * k, R - R * s)
    t = (touch[1] - THICK * s) / k                                       # so far down the face to the inner lower corner
    a = (touch[0] - t * s, touch[1] - t * k)
    corners = [a, (a[0] + THICK * k, a[1] - THICK * s), (a[0] + THICK * k + TALL * s, a[1] - THICK * s + TALL * k), (a[0] + TALL * s, a[1] + TALL * k)]
    assert abs(corners[1][1]) < 1e-9 and abs(math.hypot(*touch) ** 2 - (R * k) ** 2 - touch[1] ** 2) < 1e-9
    return [(x0 + side * x, y) for x, y in corners], touch[0] + (READ_AT - touch[1]) * s / k


@figure("f3-13-lab-leaning-books", size=(FULL, 2.1), kind="apparatus",
        alt="Two drawings of a ball of clay between two books. On the left the books stand upright, and the distance between them is D. On the right both books lean "
            "outwards. They still touch the ball, but the distance read above the ball is larger: D plus 0.3 millimetres.")
def lab_leaning_books(c):
    for x0, lean, words in ((3.0, 0.0, "the books stand upright"), (9.8, math.radians(7), "the books lean outwards")):
        c.segment((x0 - 2.6, 0), (x0 + 2.6, 0), width=0.8)
        for side in (-1, 1):
            corners, half = book(x0, lean, side)
            c.polygon(corners, fill=tint(OTHER, 0.55), color=OTHER, width=0.8)
        c.circle((x0, R), R, fill=CLAY, color=OTHER, width=0.8)
        for side in (-1, 1):
            c.path([(x0 + side * R, R + 0.15), (x0 + side * R, 3.35)], color="muted", width=0.6, dash="dotted")
            c.arrow((x0, READ_AT), (x0 + side * half, READ_AT), color=FIXED, width=0.9)
        c.label((x0, READ_AT + 0.33), r"D + 0.3\ \mathrm{mm}" if lean else "D", pos="center", color=FIXED)
        c.text((x0, -0.42), words, pos="center")
    c.view(0, 13, -0.75, 3.7)
