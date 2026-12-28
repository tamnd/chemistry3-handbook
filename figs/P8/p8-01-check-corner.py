from _p8 import REPEL, WATER, page, stack

from chb.figlib import WIDE, figure

COLOURS = "real"
LETTERS = {(2, 2, 0): "A", (1, 2, 0): "B", (1, 1, 0): "C"}


@figure("p8-01-check-corner", size=(WIDE, 2.3), kind="particles",
        alt="A cube of balls, three in each direction. The ball at a front corner has the letter A, the ball next to it on the edge "
            "of the cube has B, and the ball in the middle of the front face has C.")
def corner(c):
    page(c, WIDE, 2.3)
    stack(c, 3.7, 0.95, 1.2, lambda i, j, k: True, lambda i, j, k: (REPEL, 0.6) if (i, j, k) in LETTERS else (WATER, 0.72),
          letters=LETTERS)
