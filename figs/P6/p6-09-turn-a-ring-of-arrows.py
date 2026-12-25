"""P6, Chapter 9, fig:lef-turn-ring. The still picture of the moving figure: a ring of six arrows before and after its turn."""

from _p6_09 import (
    FULL,
    GREY,
    MANY,
    SMALL,
    STORE,
    WAY,
    arrow,
    draw_sheet,
    good,
    page,
    random_sheet,
    words,
)
from chb.figlib import figure

RING = (("right", 2, 1), ("right", 2, 0), ("down", 1, 0), ("right", 1, 0), ("right", 1, 1), ("down", 1, 2))


@figure("p6-09-turn-a-ring-of-arrows", size=(FULL, 2.75), kind="drawing",
        alt="Two sheets of sixteen points with arrows. In the left one six thick brown arrows run round a ring of two squares, all the same "
            "way. In the right one the same six arrows run the other way round. All other arrows are the same. At each point two go out.")
def f(c):
    page(c, FULL, 2.75)
    right, down = random_sheet(4, 4, 38)
    new = [list(r) for r in right], [list(r) for r in down]
    for kind, i, j in RING:
        lot = new[0] if kind == "right" else new[1]
        lot[i][j] = not lot[i][j]
    assert good(*new) and (right, down) != new
    a, y = 1.2, 5.45
    for x, s in ((1.35, (right, down)), (8.45, new)):
        draw_sheet(c, x, y, *s, a, stub=0.62, color=WAY, width=1.2, marks=RING, hue=MANY)
    arrow(c, (6.35, y - 1.5 * a), (7.1, y - 1.5 * a), color=STORE, width=1.6)
    words(c, 6.72, y - 1.5 * a + 0.75, "turn", color=MANY)
    words(c, 6.72, y - 1.5 * a + 0.38, "all six", size=SMALL, color=MANY)
    words(c, 3.15, 0.35, "before", color=GREY)
    words(c, 10.25, 0.35, "after", color=GREY)
