"""B3, Chapter 2, fig:dhm-stack-of-plates. Four pairs with the mean measures of the helix: 3.32 angstroms and 34.3 degrees from pair to pair. The outline of a plate is that of the flat bases, and it is as thick as the step, less a line. The moving figure is interactive/turn-four-pairs."""

import math

from _b3 import EDGE, page
from _b3_01 import words
from _b3_02 import RISE_A, about, plates, seen
from chb.figlib import FULL, figure


@figure("b3-02-a-stack-of-plates", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Left, four thick plates lie on each other without a gap, each turned a little against the one below, with a line of orange balls on each side. An arrow marks 0.33 nanometres from plate to plate. Right, the same stack along its axis: the plates make a fan, and an arc marks 34 degrees.")
def stack_of_plates(c):
    page(c, FULL, 3.1)
    s = 0.335
    left = seen((3.9, 4.0), s, 20, 14, 1.5 * RISE_A)
    plates(c, left, 4)
    x = 7.4
    ys = [left((0, 0, RISE_A * k))[1] for k in (1, 2)]
    for y in ys:
        c.segment((x - 0.25, y), (x + 0.15, y), color=EDGE, width=0.9)
    c.arrow((x, ys[0]), (x, ys[1]), color=EDGE, width=0.9, both=True)
    words(c, x + 0.2, sum(ys) / 2, "0.33 nm", "right")
    right = seen((11.25, 3.75), s * 1.15, 90, 90, 0)
    plates(c, right, 4, chain=False)
    ends = [math.atan2(*(right(about((0, 6), k))[j] - (3.75 if j else 11.25) for j in (1, 0))) for k in (2, 3)]
    turn = (ends[1] - ends[0] + math.pi) % (2 * math.pi) - math.pi
    if abs(abs(math.degrees(turn)) - 34.3) > 0.1:
        raise ValueError(f"the picture turns by {math.degrees(turn)} degrees")
    at = lambda r, t: (11.25 + r * math.cos(ends[0] + t * turn), 3.75 + r * math.sin(ends[0] + t * turn))
    for t in (0, 1):
        c.segment(at(2.15, t), at(2.75, t), color=EDGE, width=1.0)
    c.path([at(2.55, k / 20) for k in range(21)], color=EDGE, width=1.1)
    words(c, *at(3.0, 0.5), "34°")
    words(c, 3.9, 0.35, "from the side")
    words(c, 11.25, 0.35, "along the axis")
