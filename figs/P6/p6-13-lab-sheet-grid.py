"""P6, Chapter 13, fig:nei-lab-sheet. The sheet of the lab and its rule."""

from _p6_13 import FULL, GREY, MANY, SMALL, STORE, WAY, around, face, page, rect, words
from chb.figlib import figure


@figure("p6-13-lab-sheet-grid", size=(FULL, 3.0), kind="drawing",
        alt="Left a grid with the places 1 to 16, row by row. Outside, over each upper place stands the number of the lowest place "
            "of its column, and in the same way below, left and right. Right the rule: 0, 1 or 2 agree, turn without a die. 3 "
            "agree, turn after one six. 4 agree, turn after two sixes.")
def f(c):
    page(c, FULL, 3.0)
    a, x0, y0 = 1.25, 1.0, 1.15
    for i in range(16):
        r, k = divmod(i, 4)
        x, y = x0 + a * (k + 0.5), y0 + a * (3.5 - r)
        rect(c, x - a / 2, y - a / 2, x + a / 2, y + a / 2, color=STORE, width=1.0)
        words(c, x, y, str(i + 1))
        up, left, right, down = (str(j + 1) for j in around(i))
        if r == 0:
            words(c, x, y + a / 2 + 0.27, up, size=SMALL, color=WAY)
        if r == 3:
            words(c, x, y - a / 2 - 0.27, down, size=SMALL, color=WAY)
        if k == 0:
            words(c, x - a / 2 - 0.32, y, left, size=SMALL, color=WAY)
        if k == 3:
            words(c, x + a / 2 + 0.32, y, right, size=SMALL, color=WAY)
    words(c, 7.6, 6.65, "How many neighbours agree?", pos="right", color=STORE)
    for y, s, n, what in ((5.35, "0, 1 or 2", 0, "turn it"), (3.35, "3", 1, "one six: turn it"), (1.35, "4", 2, "two sixes: turn it")):
        c.segment((7.6, y + 0.8), (13.2, y + 0.8), color=GREY, width=0.4)
        words(c, 7.6, y + 0.2, s, pos="right", color=MANY)
        for i in range(n):
            face(c, 10.4 + 0.85 * i, y + 0.2, 6)
        if not n:
            words(c, 10.05, y + 0.2, "no throw", pos="right")
        words(c, 7.6, y - 0.5, what + (", else leave it" if n else ""), pos="right", size=SMALL)
