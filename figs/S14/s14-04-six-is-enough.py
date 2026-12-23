"""S14, Chapter 4, fig:shr-six-is-enough. BF3 and NH3 join, and the lone pair of nitrogen fills the free place at boron."""

from _s14_04 import BAD, MARK, Dots, draw, hop, page, words
from chb.figlib import FULL, figure

BF3 = Dots([("B", 0, 0), ("F", 0, 1), ("F", -1, 0), ("F", 0, -1)], {(0, 1): 1, (0, 2): 1, (0, 3): 1}, [0, 6, 6, 6])
NH3 = Dots([("N", 0, 0), ("H", 0, 1), ("H", 1, 0), ("H", 0, -1)], {(0, 1): 1, (0, 2): 1, (0, 3): 1}, [2, 0, 0, 0])
BOTH = Dots([("B", 0, 0), ("F", 0, 1), ("F", -1, 0), ("F", 0, -1), ("N", 1, 0), ("H", 1, 1), ("H", 2, 0), ("H", 1, -1)],
            {(0, 1): 1, (0, 2): 1, (0, 3): 1, (0, 4): 1, (4, 5): 1, (4, 6): 1, (4, 7): 1}, [0, 6, 6, 6, 0, 0, 0, 0])
assert BF3.brought == BF3.drawn == 24 and BF3.around(0) == 6 and NH3.full and BOTH.full and BOTH.drawn == 32


@figure("s14-04-six-is-enough", size=(FULL, 1.65), kind="drawing",
        alt="Left, boron with three lines to fluorine and an empty place on its right side, and ammonia with its lone pair turned to boron. "
            "Right, boron and nitrogen are joined by a line in a new colour, and boron has four lines.")
def six(c):
    page(c, FULL, 1.65)
    y = 2.35
    draw(c, BF3, (1.7, y), bad=(0,))
    c.circle((2.22, y), 0.17, color=BAD, width=0.9, dash="dashed")
    draw(c, NH3, (4.5, y), angles={0: [180]}, new_lone={0: 1})
    hop(c, (4.05, y + 0.12), (2.45, y + 0.1), high=0.6)
    c.arrow((6.4, y), (7.6, y), color=MARK, width=1.2)
    draw(c, BOTH, (9.9, y), new={(0, 4): 1})
    words(c, (1.7, 0.42), "six around boron", colour=BAD, size="footnotesize")
    words(c, (10.4, 0.42), "eight around boron", size="footnotesize")
