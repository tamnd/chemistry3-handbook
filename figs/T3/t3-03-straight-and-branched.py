"""T3, Chapter 3, fig:cta-arms. Seven pieces and six steps, in one row and in two arms."""

from _t3 import GREY, MASS, page, says, words
from _t3_03 import bar

from chb.figlib import figure

ROW = (6, 6, 5, 4, 3, 2, 1)                                         # how many steps each piece lives through
ARMS = ((4, 4, 3, 2), (3, 3, 2))


def into(steps):
    return sum(0.9 ** -s for s in steps) / len(steps)


assert round(into(ROW), 2) == 1.53 and round(into(ARMS[0] + ARMS[1]), 2) == 1.38
assert round(100 * 0.9 ** 6) == 53 and round(100 * 0.9 ** 4) == 66


@figure("t3-03-straight-and-branched", size=(5.3, 3.3), kind="drawing",
        alt="Above, a straight line with six dots for six steps. Two pieces enter at the first dot, and one more at each later one; the numbers at the pieces are 6, 6, 5, 4, 3, 2 and 1. 1.53 kilograms go in for one kilogram. Below, two lines with three and two dots that meet in a sixth dot. The numbers at the pieces are 4, 4, 3, 2 and 3, 3, 2. 1.38 kilograms go in.")
def arms(c):
    page(c, 5.3, 3.3)

    def piece(x, y, n):
        bar(c, x - 0.24, y - 0.24, 0.48, 0.48, MASS)
        words(c, x, y, str(n))

    def step(x, y):
        c.circle((x, y), 0.13, fill="ink", color="ink")

    def lane(x0, y, numbers, up=1):
        """One arm: the first piece on the line, the others above or below their step. Gives the x of its last step."""
        piece(x0, y, numbers[0])
        x = x0
        for n in numbers[1:]:
            c.segment((x + (0.24 if x == x0 else 0), y), (x + 1.35, y), width=1.1)
            x += 1.35
            piece(x, y + up * 0.95, n)
            c.segment((x, y + up * 0.71), (x, y), width=1.1)
            step(x, y)
        return x

    x = lane(0.7, 6.0, ROW)
    c.segment((x, 6.0), (10.1, 6.0), width=1.1, arrow="->")
    words(c, 10.2, 6.0, ["1 kg, and", f"{into(ROW):.2f} kg go in"], pos="right")
    words(c, 0.45, 5.3, "one row: 53\\% of the first piece arrive", pos="right", colour=GREY)
    x1 = lane(0.7, 3.1, ARMS[0])
    x2 = lane(2.05, 1.75, ARMS[1], up=-1)
    m = (7.0, 2.42)
    c.segment((x1, 3.1), m, width=1.1)
    c.segment((x2, 1.75), m, width=1.1)
    step(*m)
    c.segment(m, (10.1, 2.42), width=1.1, arrow="->")
    words(c, 10.2, 2.42, ["1 kg, and", f"{into(ARMS[0] + ARMS[1]):.2f} kg go in"], pos="right")
    words(c, 5.6, 4.05, "two arms: 66\\% of the first piece arrive", pos="right", colour=GREY)
    words(c, 6.2, 0.95, "square: a piece, dot: a step of 90\\%", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
