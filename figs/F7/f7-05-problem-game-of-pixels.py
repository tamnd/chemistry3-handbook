"""F7, Chapter 5, fig:mtx-pixels. A picture of 5 by 5 points before and after a quarter turn."""

from _f7 import MIRROR, TURN, page
from _f7_05 import DARK, square, tint

from chb.figlib import FULL, figure

PIECE = {(1, 0), (2, 0), (3, 0), (4, 0), (1, 1), (1, 2), (2, 2), (1, 3), (1, 4)}
MARKED = {(4, 0): TURN, (1, 3): MIRROR}


@figure("f7-05-problem-game-of-pixels", size=(FULL, 2.1), kind="drawing",
        alt="Two pictures of 5 by 5 points. Columns have the numbers 0 to 4 from the left and rows 0 to 4 from the top. Before the turn the filled points form the letter F. The point in column 4, row 0 is blue and the point in column 1, row 3 is orange. After a quarter turn against the clock the letter lies on its side. The blue point is in column 0, row 0 and the orange one in column 3, row 3.")
def pixels(c):
    page(c, FULL, 2.1)
    s = 0.78
    for x0, turned in ((1.7, False), (8.2, True)):
        for col in range(5):
            c.text((x0 + (col + 0.5) * s, 4.7), str(col), size="small", color="mutedtext")
            c.text((x0 - 0.35, 4.4 - (col + 0.5) * s), str(col), size="small", color="mutedtext")
            for row in range(5):
                square(c, (x0 + col * s, 4.4 - (row + 1) * s), (x0 + (col + 1) * s, 4.4 - row * s), color="light", width=0.6)
        for col, row in PIECE:
            new = (row, 4 - col) if turned else (col, row)
            fill = MARKED.get((col, row), tint(DARK, 0.35))
            square(c, (x0 + new[0] * s, 4.4 - (new[1] + 1) * s), (x0 + (new[0] + 1) * s, 4.4 - new[1] * s), color="white", fill=fill, width=0.8)
        square(c, (x0, 4.4 - 5 * s), (x0 + 5 * s, 4.4), color=DARK, width=1.1)
    c.arrow((6.15, 2.45), (7.25, 2.45), color=TURN, width=1.6)
    c.label((6.7, 2.85), "C_4", pos="center", color=TURN)
