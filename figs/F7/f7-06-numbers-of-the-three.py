"""F7, Chapter 6, fig:chr-numbers. Three rows of numbers for the arrow, the wheel and the pair."""

from _f7 import MIRROR, SAME, TURN, page
from _f7_06 import HEAD, INVERSION, ROWS, X, Y, move, numbers
from _f7_groups import fall

from chb.figlib import WIDE, figure


@figure("f7-06-numbers-of-the-three", size=(WIDE, 1.75), kind="drawing",
        alt="A table with the columns E, 2 C3 and 3 sigma v. The arrow on the axis has 1, 1, 1. The wheel has 1, 1, minus 1. The pair of arrows across has 2, minus 1, 0. Each row begins with a small drawing.")
def rows(c):
    page(c, WIDE, 1.75)
    lines = [ROWS["C3v"]["A1"], ROWS["C3v"]["A2"], ROWS["C3v"]["E"]]
    assert fall("C3v", [2, -1, 0]) == {"E": 1}
    at = numbers(c, 5.2, 3.55, lines, cell=(1.6, 1.0), heads=[move(n, k) for k, n in HEAD["C3v"]], head_colours=(SAME, TURN, MIRROR))
    c.segment((0.6, 3.55), (5.2, 3.55), width=0.8)
    for i, words in enumerate(("the arrow", "the wheel", "the pair")):
        y = at(i, 0)[1]
        c.text((3.3, y), words)
        if i == 0:
            c.arrow((1.2, y - 0.36), (1.2, y + 0.36), color=TURN, width=2.4)
        if i == 1:
            import math
            c.path([(1.2 + 0.42 * math.cos(t / 20), y + 0.17 * math.sin(t / 20)) for t in range(-20, 86)], color=INVERSION, width=2.0, arrow="->")
        if i == 2:
            c.arrow((0.95, y - 0.28), (1.6, y - 0.28), color=X, width=2.0)
            c.arrow((0.95, y - 0.28), (0.95, y + 0.37), color=Y, width=2.0)
