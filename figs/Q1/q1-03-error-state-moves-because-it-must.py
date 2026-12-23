"""Q1, Chapter 3, fig:ope-error-state-moves-because-it-must. Wrong: a ball runs in level 2. Right: its cloud stands still, and only a sum moves."""

from _q1_03 import GREY, INK, KINETIC, RIGHT, W95, WRONG, cloud, crossed, hard, math, page, sign, square, swing, text

from chb.figlib import figure

H = 2.55


@figure("q1-03-error-state-moves-because-it-must", size=(W95, H), kind="drawing",
        alt="Left, crossed out: a ball runs to and fro between two walls. Right, upper row: three boxes with the same cloud of two equal hills. Right, lower row: three boxes with the cloud of a sum of two levels, first in the left "
            "half, then in the middle, then in the right half.")
def moves(c):
    page(c, W95, H)
    sign(c, 0.4, 6.0, False)
    text(c, 0.75, 6.0, "a ball that runs", WRONG, "right", gap=0)
    hard(c, 0.4, 3.9, 1.9, 4.4)
    c.circle((2.1, 2.25), 0.3, n=48, color=INK, fill=KINETIC, width=0.9)
    c.arrow((2.55, 2.25), (3.7, 2.25), color=INK, width=1.3)
    c.arrow((1.65, 2.25), (0.6, 2.25), color=INK, width=1.3)
    text(c, 2.15, 1.4, "level 2", INK)
    crossed(c, 0.35, 1.75, 3.95, 4.5)
    c.segment((4.6, 0.4), (4.6, 6.2), color=GREY, width=0.5)
    sign(c, 5.3, 6.0, True)
    text(c, 5.65, 6.0, "level 2: the cloud stands", RIGHT, "right", gap=0)
    text(c, 5.65, 2.95, "a sum of levels 1 and 2: it moves", RIGHT, "right", gap=0)
    for i in range(3):
        x0 = 5.3 + 2.55 * i
        hard(c, x0, x0 + 2.0, 3.75, 5.5, w=0.1)
        cloud(c, square(2), x0, x0 + 2.0, 3.75, 0.72)
        hard(c, x0, x0 + 2.0, 0.85, 2.55, w=0.1)
        cloud(c, swing(math.pi / 2 * i), x0, x0 + 2.0, 0.85, 0.5)
        if i:
            for y in (4.5, 1.6):
                c.arrow((x0 - 0.42, y), (x0 - 0.13, y), color=INK, width=0.9)
    text(c, 8.85, 0.38, "time runs to the right", INK)
