"""E1, Chapter 9, fig:scl-trap. The water in the bend keeps the air of the sewer out."""

from _e1 import page
from _e1_09 import BAD, GOOD
from _e1_09b import basin, bend, full, pipe

from chb.figlib import FULL, figure


@figure("e1-09-why-the-trap-has-water", size=(FULL, 2.0), kind="drawing",
        alt="Two basins with a bent pipe. Left: water stands in the bend, and an arrow for the air of the sewer stops at it. Right: the bend "
            "is dry, and the air goes through the pipe up into the room.")
def trap(c):
    page(c, FULL, 2.0)
    for k in (0, 1):
        x, y = 1.8 + 6.8 * k, 3.4
        pts, low = bend(x, y, 0.75, 1.45, 1.3)
        pipe(c, pts, 0.62, () if k else full(pts, low, x))
        basin(c, x, y, 3.0, 0.9)
        end = pts[-1]
        colour = BAD if k else GOOD
        if k:
            c.path([(end[0] - 0.1, end[1]), (x + 2.0, end[1]), (x + 1.5, end[1] - 0.45), (x + 1.45, low - 0.1), (x + 1.1, low - 0.68), (x + 0.4, low - 0.68), (x + 0.05, low - 0.1),
                    (x, y + 1.2)], color=colour, width=1.5, arrow="->")
        else:
            c.arrow((end[0] - 0.1, end[1]), (x + 1.75, end[1]), color=colour, width=1.5)
        c.text((x + 2.1, y + 1.2), "dry: the way is open" if k else "water: the door is shut", pos="right", gap=0)
        c.text((end[0] + 0.15, end[1]), "sewer", pos="right", gap=0, color="mutedtext")
