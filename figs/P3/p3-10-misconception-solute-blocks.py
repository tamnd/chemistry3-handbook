"""P3, Chapter 10, fig:mix-misconception-solute-blocks. Places at a surface, and patterns in the whole liquid."""

from _p3 import page
from _p3_10 import FIRST, SECOND, ball, lines, tint

from chb.figlib import FULL, figure

H = 2.8
PATTERNS = (((1, 2),), ((3, 0),), ((0, 1),), ((2, 1),), ((3, 2),), ((1, 0),))


@figure("p3-10-misconception-solute-blocks", size=(FULL, H), kind="particles",
        alt="Left, a surface with seven places: two have a brown stranger, and blue molecules leave from and come back to the other places. Right, six small boxes "
            "with the same molecules, eleven blue and one brown, and the brown one stands at another place in each box.")
def blocks(c):
    page(c, FULL, H)
    x = [0.95 + 0.72 * i for i in range(7)]
    c.path([(0.5, 1.2), (5.75, 1.2), (5.75, 3.2), (0.5, 3.2)], color=None, closed=True, fill=tint(SECOND, 0.88))
    c.path([(0.5, 5.8), (0.5, 1.2), (5.75, 1.2), (5.75, 5.8)], width=1.0)
    for j, row in enumerate(("wwswwsw", "wswwwww", "wwwwsww")):
        for i, s in enumerate(row):
            ball(c, (x[i], 2.87 - 0.6 * j), FIRST if s == "s" else SECOND, 0.27)
    for i in (0, 4):
        ball(c, (x[i], 4.75), SECOND, 0.27)
        c.arrow((x[i], 3.25), (x[i], 4.38), color=SECOND, width=1.1)
    for i in (3, 6):
        ball(c, (x[i], 4.75), SECOND, 0.27)
        c.arrow((x[i], 4.4), (x[i], 3.28), color="muted", width=1.1, dash="dashed")
    c.text((3.1, 6.4), "count places at the surface")
    lines(c, (3.1, 0.55), ("right for equal sizes",))
    for k, p in enumerate(PATTERNS):
        x0, y0 = 6.95 + 2.1 * (k % 3), 3.75 - 2.5 * (k // 3)
        c.rounded_rect(x0, y0, x0 + 1.8, y0 + 1.95, 0.06, width=0.7, color="ink")
        for i in range(4):
            for j in range(3):
                ball(c, (x0 + 0.27 + 0.42 * i, y0 + 0.4 + 0.57 * j), FIRST if (i, j) in p else SECOND, 0.18)
    c.text((9.95, 6.4), "count patterns in the liquid")
    lines(c, (9.95, 0.55), ("right for every thin solution",))
