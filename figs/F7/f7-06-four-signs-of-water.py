"""F7, Chapter 6, fig:chr-four-signs. The table of water: two free signs and their product."""

from _f7 import MIRROR, SAME, TURN, page
from _f7_06 import HEAD, RIGHT, ROWS, move, numbers, row, square, tint

from chb.figlib import WIDE, figure


@figure("f7-06-four-signs-of-water", size=(WIDE, 2.2), kind="drawing",
        alt="The table of C2v. A1 has 1, 1, 1, 1. A2 has 1, 1, minus 1, minus 1. B1 has 1, minus 1, 1, minus 1. B2 has 1, minus 1, minus 1, 1. The columns C2 and sigma x z have a coloured ground and the words free choice. An arrow leads from them to the last column with the word product.")
def signs(c):
    page(c, WIDE, 2.2)
    lines = ROWS["C2v"]
    assert all(v[1] * v[2] == v[3] for v in lines.values()) and len({v[1:3] for v in lines.values()}) == 4
    square(c, (3.75, 1.0), (7.35, 5.1), color=None, fill=tint(TURN, 0.86))
    square(c, (7.45, 1.0), (9.15, 5.1), color=None, fill=tint(RIGHT, 0.86))
    numbers(c, 2.0, 4.35, list(lines.values()), cell=(1.8, 0.8), side=[row(r) for r in lines], heads=[move(n, k) for k, n in HEAD["C2v"]], head_colours=(SAME, TURN, MIRROR, MIRROR))
    c.text((5.55, 0.5), "two free choices", size="small", color=TURN)
    c.text((8.3, 0.5), "the product", size="small", color=RIGHT)
    c.arrow((6.95, 0.5), (7.3, 0.5), color="muted", width=1.2)
