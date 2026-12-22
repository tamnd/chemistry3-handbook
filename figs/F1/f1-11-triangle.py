"""F1, Chapter 11, fig:cha-triangle. The triangle of Pascal down to ten places."""

from _f1_11 import HEAVY, LIGHT, MARK, ways

from chb.figlib import FULL, figure, tint

DX, DY = 1.28, 0.62


def at(n, k):
    return DX * (k - n / 2), -DY * n


@figure("f1-11-triangle", size=(FULL, 2.95), kind="drawing",
        alt="A triangle of numbers with a row for 0 to 10 places. The row for four places is 1, 4, 6, 4, 1. In the next row "
            "the 10 is marked, and two short lines come to it from the 4 and the 6 above it. The row for ten places is 1, 10, 45, 120, "
            "210, 252, 210, 120, 45, 10, 1, and its 210 for four heavy atoms is marked.")
def triangle(c):
    row = [1]
    for n in range(11):
        assert row == [ways(n, k) for k in range(n + 1)]
        c.text((-DX * 5.9, -DY * n), str(n), pos="center", color="muted")
        for k, w in enumerate(row):
            mark = {(4, 1): LIGHT, (4, 2): LIGHT, (5, 2): HEAVY, (10, 4): MARK}.get((n, k))
            x, y = at(n, k)
            if mark:
                c.rounded_rect(x - 0.4, y - 0.24, x + 0.4, y + 0.24, 0.12, fill=tint(mark, 0.8), color=mark, width=0.8)
            c.text((x, y), str(w), pos="center")
        row = [a + b for a, b in zip([0, *row], [*row, 0], strict=True)]
    c.text((-DX * 5.9, DY * 0.95), "places", pos="center", color="muted")
