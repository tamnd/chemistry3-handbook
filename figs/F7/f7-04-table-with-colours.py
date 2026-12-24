"""F7, Chapter 4, fig:mtb-colours. The table of ammonia in two shades: turns and mirrors."""

from _f7 import page
from _f7_04 import MIRROR, SIX, SOFT, TURN, grid, product

from chb.figlib import WIDE, figure


@figure("f7-04-table-with-colours", size=(WIDE, 2.35), kind="drawing",
        alt="The full table of the six moves of ammonia. The upper left block of nine boxes and the lower right one are blue and hold E and the turns. The upper right block and the lower left one are orange and hold the mirrors.")
def colours(c):
    page(c, WIDE, 2.35)
    box = grid(c, 1.6, 5.75, SIX, product(SIX), 0.78, shade=lambda i, j, n: SOFT[MIRROR if n[0] == "s" else TURN])
    c.segment((box(0, 2)[0] + 0.39, 4.97), (box(0, 2)[0] + 0.39, 0.29), width=1.3)
    c.segment((2.38, box(2, 0)[1] - 0.39), (7.06, box(2, 0)[1] - 0.39), width=1.3)
    for y, fill, word in ((3.9, SOFT[TURN], "a turn, or $E$"), (3.1, SOFT[MIRROR], "a mirror")):
        c.path([(7.6, y - 0.2), (8.0, y - 0.2), (8.0, y + 0.2), (7.6, y + 0.2)], closed=True, color="muted", fill=fill, width=0.6)
        c.text((8.15, y), word, pos="right", size="small", tick=True, gap=0)
