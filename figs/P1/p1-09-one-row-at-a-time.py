"""P1, Chapter 9, fig:bon-one-row-at-a-time. A fault runs through a piece of copper, and the upper half has moved by one atom."""

import math

from _p1_09 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

HIGH, WIDTH, N = 3 ** 0.5 / 2, 1.0, 9                  # the height of a row, the half width of the fault, atoms in a row


def slip(x, at):
    """How far the upper half has moved over the lower one at the place x, in atoms, when the fault is at `at`: 1 behind
    the fault and 0 ahead of it."""
    return 0.5 - math.atan((x - at) / WIDTH) / math.pi


@figure("p1-09-one-row-at-a-time", size=(FULL, 1.95), panels=3, kind="crystal",
        alt="Six rows of copper atoms in three moments. First: the whole piece, with an arrow to the right at its upper half. "
            "Second: the three upper rows have moved by one atom on the left side only. In the middle a few atoms of the two "
            "rows that touch do not fit on each other, and they are marked. Third: the whole upper half has moved by one "
            "atom, and the pattern is the same as at the start.")
def one_row_at_a_time(*panels):
    names = ("before", "the fault on its way", "after")
    for c, at, words in zip(panels, (-99, 4.6, 99), names, strict=True):
        c.view(-1.0, 10.4, -0.6, 5.8)
        c.caption = words
        for y in range(6):
            top = y > 2
            for x in range(N):
                p = x + 0.5 * (y % 2)
                u = slip(p, at) if abs(at) < 50 else float(at > 50)
                # The upper rows are pressed together at the fault and the lower ones pulled apart, half each.
                side = (0.5 + u) / 2 if top else (0.5 - u) / 2
                side = side if abs(at) < 50 else u * top
                fault = abs(at) < 50 and y in (2, 3) and 0.2 < u < 0.8
                c.circle((p + side, HIGH * y + (0.16 if top else 0) * 4 * u * (1 - u)), 0.41,
                         fill=tint(MARK, 0.25) if fault else tint(el.colour("Cu"), 0.35), color="ink", width=0.5)
        if at < 0:
            c.arrow((-0.6, 5.35), (2.6, 5.35), color=MARK, width=2.0)
