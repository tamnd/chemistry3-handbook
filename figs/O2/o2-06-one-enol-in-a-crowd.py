"""O2, Chapter 6, fig:alp-crowd. 1724 squares of 1000 molecules, and the one with an enol in it."""

from _o2 import page
from _o2_01 import say
from _o2_06 import HOP
from _o2_numbers import ENOL

from chb.figlib import FULL, figure

H = 2.45
TOTAL = round(1 / ENOL["ethanal"] / 1000)
COLS, ONE = 66, 1100


@figure("o2-06-one-enol-in-a-crowd", size=(FULL, H), aspect="auto", kind="particles",
        alt="A field of 1724 small grey squares in 27 rows. One square is red and has a ring round it.")
def crowd(c):
    page(c, FULL, H)
    assert TOTAL == 1724
    step, top = 0.2, 6.05
    for k in range(TOTAL):
        i, j = k % COLS, k // COLS
        x, y = 0.13 + step * i, top - step * j
        mine = k == ONE
        r = 0.095 if mine else 0.07
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color=None, fill=HOP if mine else "#B8BEC8")
        if mine:
            spot = (x, y)
    c.circle(spot, 0.24, color=HOP, width=1.2)
    c.polygon([(0.13, 0.12), (0.27, 0.12), (0.27, 0.26), (0.13, 0.26)], color=None, fill="#B8BEC8")
    say(c, 0.45, 0.2, "1000 molecules of ethanal", pos="right")
    c.polygon([(6.6, 0.1), (6.78, 0.1), (6.78, 0.28), (6.6, 0.28)], color=None, fill=HOP)
    say(c, 6.95, 0.2, "1000 molecules, and one of them is an enol", HOP, "right")
