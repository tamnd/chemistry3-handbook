"""F7, Chapter 1, fig:kal-nothing. Four flat things with their turns. The small mark shows which turn was done."""

from _f7 import SAME, TURN, page
from _f7_01 import DARK, PAPER, WRONG, flat, letter, windmill

from chb.figlib import FULL, figure


def square(c, at, turn):
    c.path(flat([(-0.6, -0.6), (0.6, -0.6), (0.6, 0.6), (-0.6, 0.6)], at, 1, turn), closed=True, color=DARK, fill=PAPER, width=1.0)
    c.circle(flat([(0.4, 0.4)], at, 1, turn)[0], 0.075, fill=WRONG, color=None)


def f(c, at, turn):
    letter(c, "F", at, 1.1, turn)


def n(c, at, turn):
    letter(c, "N", at, 1.1, turn)
    c.circle(flat([(-0.6, 0.45)], at, 1, turn)[0], 0.075, fill=WRONG, color=None)


def mill(c, at, turn):
    windmill(c, at, 0.8, turn=turn, dot=0)


@figure("f7-01-do-nothing-counts", size=(FULL, 3.5), kind="drawing",
        alt="Four rows. The letter F has one picture, do nothing, and the number 1. The letter N has two, do nothing and 180 degrees. A windmill has three, do nothing, 120 and 240 degrees. A square has four, do nothing, 90, 180 and 270 degrees. A red mark shows each turn.")
def nothing(c):
    page(c, FULL, 3.5)
    c.text((1.6, 8.55), "do nothing", color=SAME)
    c.text((7.0, 8.55), "turns", color=TURN)
    c.text((12.2, 8.55), "number")
    for row, (draw, order) in enumerate(((f, 1), (n, 2), (mill, 3), (square, 4))):
        y = 7.35 - 2.05 * row
        for k in range(order):
            x = 1.6 + 2.7 * k
            draw(c, (x, y), 360 * k / order)
            c.label((x + 1.25, y - 0.6), "E" if k == 0 else f"{360 * k // order}^\\circ", pos="center", color=SAME if k == 0 else TURN)
        c.label((12.2, y), str(order), pos="center", size="large")
        if row:
            c.segment((0.2, y + 1.03), (13.2, y + 1.03), color="light", width=0.6)
