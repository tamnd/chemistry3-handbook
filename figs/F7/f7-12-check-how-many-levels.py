"""F7, Chapter 12, fig:brk-check-levels. The row T1u with its characters, and the boxes D4h and D3 as questions."""

from _f7 import move
from _f7_12 import HEAD, ROWS, TURN, bond, colour, group, page, paint, pull, row, shelf, six, spot3, tie

from chb.figlib import WIDE, figure


@figure("f7-12-check-how-many-levels", size=(WIDE, 2.5), kind="drawing",
        alt="In the middle a level with three places and the name T1u. Two broken lines lead to the left and to the right, each to a question mark. Left stands the box D4h with an octahedron that is long along one axis. Right stands the box D3 with an octahedron seen along a three-fold axis, whose ligands are joined in pairs by three blades.")
def ask(c):
    page(c, WIDE, 2.5)
    x0 = 4.45
    shelf(c, x0, 3.4, 1.9, "", many=3, color=TURN, width=2.6)
    c.label((x0 + 0.95, 3.85), row("T1u"), pos="center", color=TURN)
    for k, (n, m) in enumerate(HEAD["Oh"][:5]):
        c.label((x0 - 0.45 + 0.7 * k, 5.85), move(m, n), pos="center", size="small", color=colour(m))
        c.label((x0 - 0.45 + 0.7 * k, 5.3), str(ROWS["Oh"]["T1u"][k]), pos="center", size="small")
    for x, y, g in ((1.35, 3.6, "D4h"), (9.45, 3.6, "D3")):
        v = (28, 20, 0.95, (x, y)) if g == "D4h" else (-45, 35.264, 1.15, (x, y))
        parts = six(c, v, pull(0.13) if g == "D4h" else ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)), r=0.18)
        if g == "D3":
            for a, b in (((0, 0, 1), (-1, 0, 0)), ((1, 0, 0), (0, -1, 0)), ((0, 1, 0), (0, 0, -1))):
                m = tuple(0.68 * (p + q) for p, q in zip(a, b, strict=True))
                parts += bond(c, v, a, m, color="#A16207", width=2.4) + bond(c, v, m, b, color="#A16207", width=2.4)
                assert spot3(m, v)
        paint(parts)
        c.label((x, 1.45), group(g), pos="center")
        left = g == "D4h"
        tie(c, (x0 - 0.1 if left else x0 + 2.0, 3.4), (3.2 if left else 7.6, 3.4))
        c.label((2.85 if left else 7.95, 3.4), "?", pos="center", size="large")
