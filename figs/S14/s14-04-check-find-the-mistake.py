"""S14, Chapter 4, fig:shr-check-find-the-mistake. Three drawings with one mistake each."""

from _s14_04 import Dots, draw, page, words
from chb.figlib import WIDE, figure

FEW = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, 1): 1, (0, 2): 1, (0, 3): 1})
MANY = Dots([("C", 0, 0), ("H", -1, 0), ("H", 0, -1), ("F", 1, 0), ("H", 0, 1)], {(0, k): 1 for k in range(1, 5)}, [2, 0, 0, 6, 0])
TWICE = Dots([("H", 0, 0), ("H", 1, 0), ("O", 2, 0)], {(0, 1): 1, (1, 2): 1}, [0, 0, 4])
assert FEW.drawn == FEW.brought - 2 and MANY.drawn == MANY.brought + 2 and TWICE.drawn == TWICE.brought and TWICE.around(1) == 4


@figure("s14-04-check-find-the-mistake", size=(WIDE, 1.35), aspect="auto", kind="drawing",
        alt="Three drawings. A: nitrogen with three lines to hydrogen and no dots. B: carbon with four lines, to three H and one F, and "
            "one lone pair on carbon and three on fluorine. C: H, H and O in a row, with a line between each two and two lone pairs on O.")
def find_the_mistake(c):
    page(c, WIDE, 1.35)
    draw(c, FEW, (1.6, 2.1), bond=0.95)
    draw(c, MANY, (5.0, 1.95), bond=0.95, angles={0: [45]})
    draw(c, TWICE, (7.9, 1.95), bond=0.95)
    for x, t in ((1.6, "A"), (5.0, "B"), (8.85, "C")):
        words(c, (x, 0.3), t)
