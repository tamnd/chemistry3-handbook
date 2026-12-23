"""S14, Chapter 9, fig:gec-peel. The toe of the gecko on a wall: pulled along the wall, and rolled up from the tip."""

import math

from _s14 import PULL, PUSH
from _s14_09 import HOLD

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"                                   # the skin of the animal
SKIN, GLASS = "#8A6A3B", "#9FB4C0"
WALL, PAD, ROWS, LAST = 1.7, 2.35, 14, 8            # x of the wall and of the pad, rows of hairs, the last row that holds


def place(k, rolled):
    """The root of the row k on the pad, and the direction from the wall to the pad there."""
    y = 0.8 + 0.3 * k
    if not rolled or k <= LAST:
        return (PAD, y), (1.0, 0.0)
    r, y0 = 1.15, 0.8 + 0.3 * LAST
    a = 0.3 * (k - LAST) / r
    return (PAD + r - r * math.cos(a), y0 + r * math.sin(a)), (math.cos(a), -math.sin(a))


@figure("s14-09-peel-at-an-angle", size=(FULL, 2.45), panels=2, kind="drawing",
        alt="Two drawings of a toe on a wall of glass. (a) The toe lies along the wall, an arrow pulls it down along the wall, and all rows of hairs hold. (b) The tip of "
            "the toe is rolled up, away from the wall. The rows above have let go, one row in colour is loaded, and the rows below still touch.")
def peel(*panels):
    for c, rolled, words in zip(panels, (False, True), ("pulled along the wall", "rolled up, row by row"), strict=True):
        c.caption = words
        c.fixed = 1.0
        c.view(0, 6.4, 0, 5.3)
        c.polygon([(0.9, 0.2), (WALL, 0.2), (WALL, 5.2), (0.9, 5.2)], color=None, fill=tint(GLASS, 0.45), layer=BACK)
        c.segment((WALL, 0.2), (WALL, 5.2), width=1.2)
        c.text((1.3, 2.7), "wall", size="small")
        inner = [place(k, rolled) for k in range(ROWS)]
        outer = [(p[0] + 0.5 * n[0], p[1] + 0.5 * n[1]) for p, n in inner]
        c.path([(PAD, 0.4)] + [p for p, _ in inner] + outer[::-1] + [(PAD + 0.5, 0.4)], closed=True, fill=tint(SKIN, 0.5), width=1.0)
        for k, (p, n) in enumerate(inner):
            on = not rolled or k <= LAST
            colour = HOLD if not rolled else PUSH if k == LAST else SKIN
            tip = (WALL + 0.03, p[1] + 0.16) if on else (p[0] - 0.6 * n[0] + 0.1 * n[1], p[1] - 0.6 * n[1] - 0.1 * n[0])
            for s in (-0.05, 0.05):
                c.segment((p[0], p[1] + s), (tip[0], tip[1] + s), color=colour, width=2.0 if colour != SKIN else 0.9)
        if rolled:
            c.text((3.15, 3.0), "this row lets go now", pos="right", gap=0, size="small", color=PUSH)
            c.text((3.15, 1.6), "these wait", pos="right", gap=0, size="small")
            q = outer[-1]
            c.arrow((q[0] + 0.1, q[1] + 0.05), (q[0] + 1.0, q[1] - 0.45), color=PULL, width=1.8)
        else:
            c.arrow((3.3, 3.4), (3.3, 1.7), color=PULL, width=1.8)
            c.text((3.5, 2.75), "the weight pulls", pos="right", gap=0, size="small", color=PULL)
            c.text((3.5, 2.3), "along the wall", pos="right", gap=0, size="small", color=PULL)
            c.text((3.15, 4.4), "all rows hold", pos="right", gap=0, size="small", color=HOLD)
