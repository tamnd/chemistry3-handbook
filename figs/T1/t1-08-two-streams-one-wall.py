"""T1, Chapter 8, Section 4. A heat exchanger with two lines of account: round the whole, and round one stream."""

from _t1 import ENERGY, arrow, dotted_box, page, tint, words
from _t1_08 import COLD, HOT, METAL, rect

from chb.figlib import FULL, figure

H = 2.35


@figure("t1-08-two-streams-one-wall", size=(FULL, H), kind="apparatus",
        alt="Two drawings of the same heat exchanger: a hot stream runs above a wall to the right, a cold stream runs below it to the left, and heat goes down through the wall. In the left drawing the dotted line goes round both streams, and no heat crosses it. In the right drawing it goes round the cold stream only, and the heat crosses it.")
def way(c):
    page(c, FULL, H)
    for k in range(2):
        x0 = 1.35 + 6.75 * k
        x1 = x0 + 4.1
        top, wall, low = 4.45, 3.15, 1.85
        rect(c, x0, wall + 0.12, x1, top, width=1.2, fill=tint(HOT, 0.75))
        rect(c, x0, low, x1, wall - 0.12, width=1.2, fill=tint(COLD, 0.78))
        rect(c, x0, wall - 0.12, x1, wall + 0.12, width=1.0, fill=tint(METAL, 0.1))
        m, n = (top + wall) / 2 + 0.06, (low + wall) / 2 - 0.06
        arrow(c, [(x0 - 1.15, m), (x0 + 1.0, m)], colour=HOT, width=1.5)
        arrow(c, [(x1 - 1.0, m), (x1 + 1.0, m)], colour=HOT, width=1.5)
        arrow(c, [(x1 + 1.0, n), (x1 - 1.0, n)], colour=COLD, width=1.5)
        arrow(c, [(x0 + 1.0, n), (x0 - 1.15, n)], colour=COLD, width=1.5)
        for d in (-0.6, 0.0, 0.6):
            arrow(c, [((x0 + x1) / 2 + d, m + 0.15), ((x0 + x1) / 2 + d, n - 0.05)], "energy")
        if k == 0:
            dotted_box(c, x0 - 0.35, low - 0.4, x1 + 0.35, top + 0.4)
        else:
            dotted_box(c, x0 - 0.35, low - 0.4, x1 + 0.35, wall - 0.02)
        words(c, (x0 + x1) / 2, 5.45, ("round the whole", "round the cold stream")[k])
        words(c, (x0 + x1) / 2, 0.75, ("no heat crosses the line", "the heat crosses the line")[k], colour=ENERGY)
