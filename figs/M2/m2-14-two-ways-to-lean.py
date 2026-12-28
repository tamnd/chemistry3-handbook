"""M2, Chapter 14, fig:flp-two-ways. A net that stands straight in the heat, and leans to one side or to the other in the cold. Both ways can meet in one row."""

from _m2_14 import (
    BACK,
    COLD,
    FULL,
    HOT,
    MARK,
    SECOND,
    arrow,
    figure,
    note,
    page,
    say,
    tint,
)

U, LEAN, ROWS, COLS = 0.62, 0.22, 7, 5
MIDDLE = 3


def net(c, x, y, lean, inks):
    """Rows of atoms. The row MIDDLE stands still, and the rows above and below shift away from it by the lean."""
    def at(i, j):
        return x + U * (i + lean * abs(j - MIDDLE)), y + U * j
    for j in range(ROWS):
        ink = inks[0] if j < MIDDLE else inks[1]
        for i in range(COLS):
            if i + 1 < COLS and j + 1 < ROWS:
                c.polygon([at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)], color=ink, width=0.9, fill=tint(ink, 0.82), layer=BACK)
    for j in range(ROWS):
        for i in range(COLS):
            c.circle(at(i, j), 0.085, color="ink", width=0.5, fill="ink", layer=MARK)
    return at


@figure("m2-14-two-ways-to-lean", size=(FULL, 2.5), kind="drawing",
        alt="Left a net of upright squares, the hot form. An arrow leads to the right, where the same net is cold: above a red line all cells lean to the right, below it they lean the other way, and both parts share the row of atoms on the line.")
def ways(c):
    page(c, FULL, 2.5)
    net(c, 1.6, 1.4, 0, (HOT, HOT))
    say(c, 1.6 + 2 * U, 5.85, "hot", color=HOT)
    arrow(c, (5.2, 3.25), (6.6, 3.25))
    say(c, 5.9, 3.65, "it gets colder")
    at = net(c, 7.7, 1.4, LEAN, (SECOND, COLD))
    a, b = at(0, MIDDLE), at(COLS - 1, MIDDLE)
    c.segment((a[0] - 0.45, a[1]), (b[0] + 0.45, b[1]), color="#BE123C", width=2.4, layer=MARK)
    say(c, b[0] + 0.6, a[1], "shared row", pos="right", color="#BE123C")
    say(c, b[0] + 0.95, a[1] + 1.25, "one way", pos="right", color=COLD)
    say(c, b[0] + 0.95, a[1] - 1.25, "the other way", pos="right", color=SECOND)
    note(c, 13.2, 0.35)
