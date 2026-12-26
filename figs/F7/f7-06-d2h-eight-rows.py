"""F7, Chapter 6, fig:chr-d2h. The table of a brick, with its upper left quarter."""

from _f7 import INVERSION, TURN, page
from _f7_06 import HEAD, KIND, ROWS, crossed, move, numbers, row, square, tint

from chb.figlib import FULL, figure


@figure("f7-06-d2h-eight-rows", size=(FULL, 2.75), kind="drawing",
        alt="The table of the group D2h with eight rows and eight columns. A blue frame holds the upper left quarter: 1, 1, 1, 1, then B1 with 1, 1, minus 1, minus 1, B2 with 1, minus 1, 1, minus 1, and B3 with 1, minus 1, minus 1, 1. The quarters at its right and under it are the same. The lower right quarter, in purple, has all signs reversed.")
def brick(c):
    page(c, FULL, 2.75)
    lines = ROWS["D2h"]
    values = list(lines.values())
    for i in range(4):
        for j in range(4):
            v = values[i][j]
            assert (values[i][j + 4], values[i + 4][j], values[i + 4][j + 4]) == (v, v, -v)
    pairs = crossed("D2h")
    assert sum(a != b for a, b, *_ in pairs) == 28 and all(s == (8 if a == b else 0) for a, b, _, s in pairs)
    x, y, w, h = 1.75, 5.95, 1.42, 0.62
    for a, b, color in ((0, 0, TURN), (0, 1, None), (1, 0, None), (1, 1, INVERSION)):
        if color:
            square(c, (x + 4 * w * b + 0.05, y - 4 * h * (a + 1) + 0.04), (x + 4 * w * (b + 1) - 0.05, y - 4 * h * a - 0.05), color=color, fill=tint(color, 0.88), width=1.4)
    numbers(c, x, y, values, cell=(w, h), side=[row(r) for r in lines], heads=[move(n, k) for k, n in HEAD["D2h"]], head_colours=[INVERSION if n == "i" else KIND[n[0]] for _, n in HEAD["D2h"]])
    c.text((x + 2 * w, 0.5), "the three half turns", size="small", color=TURN)
    c.text((x + 6 * w, 0.5), "the same with the sign reversed", size="small", color=INVERSION)
