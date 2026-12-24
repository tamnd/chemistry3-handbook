"""F7, Chapter 1, fig:kal-card. The eight ways of a square card in its frame. The dot follows one corner."""

from _f7 import TURN, page
from _f7_01 import DARK, SHADE, WRONG, flat

from chb.figlib import FULL, figure

CORNER = (0.52, 0.52)


@figure("f7-01-card-in-its-frame", size=(FULL, 2.5), kind="drawing",
        alt="Two rows of four square cards in frames. In the upper row the blue side is up, and a dot stands in each of the four corners in turn. In the lower row the card has been turned over, and the dot again stands in each of the four corners.")
def card(c):
    page(c, FULL, 2.5)
    seen = set()
    for row, flip in enumerate((False, True)):
        y = 4.6 - 2.65 * row
        for k in range(4):
            x = 4.2 + 2.6 * k
            c.path(flat([(-1, -1), (1, -1), (1, 1), (-1, 1)], (x, y), 0.95), closed=True, color="muted", width=1.6)
            c.path(flat([(-1, -1), (1, -1), (1, 1), (-1, 1)], (x, y), 0.78), closed=True, color=DARK, fill=SHADE if not flip else "#B9CBE6", width=1.0)
            p = flat([CORNER], (0, 0), 1, 90 * k, flip)[0]
            seen.add((round(p[0], 3), round(p[1], 3), flip))
            c.circle((x + p[0], y + p[1]), 0.1, fill=WRONG if not flip else "white", color=WRONG, width=1.4)
            c.label((x, y - 0.05), f"{90 * k}^\\circ", pos="center", color=TURN)
        c.text((0.1, y + 0.25), "one side" if not flip else "turned over,", pos="right", gap=0)
        c.text((0.1, y - 0.25), "up" if not flip else "then a turn", pos="right", gap=0)
    assert len(seen) == 8
