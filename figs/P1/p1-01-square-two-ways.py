"""P1, Chapter 1, fig:ato-square-two-ways. A walker at the place 3 takes one more step, to either side."""

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

U = 0.36                                                  # cm for one step
PLACES = (2, 3, 4)
assert ((3 - 1) ** 2 + (3 + 1) ** 2) / 2 == 3 ** 2 + 1 == 10


def square(c, x, n, fill):
    for i in range(n):
        for j in range(n):
            c.path([(x + i * U, j * U), (x + (i + 1) * U, j * U), (x + (i + 1) * U, (j + 1) * U), (x + i * U, (j + 1) * U)],
                   closed=True, fill=fill, width=0.6)


@figure("p1-01-square-two-ways", size=(FULL, 1.9), kind="drawing",
        alt="In the middle left a square of 3 by 3 small squares, for a walker at the place 3. Two arrows go to a square of "
            "2 by 2 for tails and one of 4 by 4 for heads. The mean of 4 and 16 is 10, one more than 9.")
def square_two_ways(c):
    square(c, 0.0, 3, tint(GRAIN, 0.6))
    c.text((1.5 * U, -0.4), "place 3")
    c.text((1.5 * U, -0.85), "square 9")
    c.text((2.6, 1.05), "one more step", color=MARK)
    c.arrow((1.6, 0.55), (3.7, 0.55), color=MARK, width=1.3)
    square(c, 4.5, 2, tint(GRAIN, 0.6))
    c.text((4.5 + U, -0.4), "tails: place 2")
    c.text((4.5 + U, -0.85), "square 4")
    square(c, 7.4, 4, tint(GRAIN, 0.6))
    c.text((7.4 + 2 * U, -0.4), "heads: place 4")
    c.text((7.4 + 2 * U, -0.85), "square 16")
    c.text((11.4, 1.15), "mean of 4 and 16")
    c.text((11.4, 0.7), "is 10,")
    c.text((11.4, 0.25), "one more than 9")
