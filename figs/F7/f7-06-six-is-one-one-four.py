"""F7, Chapter 6, fig:chr-six. Six boxes, filled by two squares of one box and a square of four."""

from _f7 import MIRROR, TURN, page
from _f7_06 import INVERSION, ROWS, row, square, tint

from chb.figlib import WIDE, figure


@figure("f7-06-six-is-one-one-four", size=(WIDE, 1.9), kind="drawing",
        alt="A field of two lines with three boxes each. The two boxes at the left have the names A1 and A2. The four boxes at the right form one square with the name E. Beside the field stands 1 plus 1 plus 4 is 6.")
def six(c):
    page(c, WIDE, 1.9)
    x, y, s = 0.9, 0.6, 1.8
    for p, n, k, color in (((x, y + s), "A1", 1, TURN), ((x, y), "A2", 1, MIRROR), ((x + s, y), "E", 2, INVERSION)):
        assert ROWS["C3v"][n][0] == k
        square(c, p, (p[0] + k * s, p[1] + k * s), color=color, fill=tint(color, 0.8), width=1.8)
        c.label((p[0] + k * s / 2, p[1] + k * s / 2), row(n), pos="center", color=color)
    for sign in (-1, 1):
        for dx, dy in ((sign, 0), (0, sign)):
            c.segment((x + 2 * s + 0.4 * dx, y + s + 0.4 * dy), (x + 2 * s + s * dx, y + s + s * dy), color=INVERSION, width=0.7, dash="dashed")
    c.label((8.6, 2.75), "1^2 + 1^2 + 2^2 = 6", pos="center")
    c.text((8.6, 1.95), "six boxes, six moves", size="small")
