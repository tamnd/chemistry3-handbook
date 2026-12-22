"""F1, Chapter 3, fig:bal-way-back. The three moves on two rows of the propane table, and the move that undoes each."""

from fractions import Fraction as F

from _f1_03 import GREEN, PROPANE, RED, excess, grid

from chb.figlib import FULL, figure

C, H, _ = PROPANE
MOVES = (
    ("swap", [H, C], "swap again", (0, 1)),
    ("first row divided by 3", [[F(a, 3) for a in C], H], "times 3", (0,)),
    ("second row minus 8 times the first", None, "plus 8 times the first", (1,)),
)
ANSWER = (-1, -5, 3, 4)


@figure("f1-03-way-back", size=(FULL, 3.1), kind="drawing",
        alt="Three pairs of small tables with two rows, with an arrow to the right and one back. Swap two rows, and swap again. Divide the first row by 3, and "
            "multiply it by 3. Take away 8 times the first row from the second, and add it again.")
def way_back(c):
    for k, (word, new, back, marks) in enumerate(MOVES):
        y = 7.6 - 3.0 * k
        old = [C, H] if k < 2 else [[F(a, 3) for a in C], H]
        if new is None:
            new = [old[0], [a - 8 * b for a, b in zip(H, old[0], strict=True)]]
            assert [a + 8 * b for a, b in zip(new[1], new[0], strict=True)] == H
        assert not any(excess(old, ANSWER)) and not any(excess(new, ANSWER))
        grid(c, (1.0, y), old, dx=1.05, dy=0.95)
        grid(c, (14.4, y), new, dx=1.05, dy=0.95, shade={(i, j): RED for i in marks for j in range(4)})
        c.arrow((5.6, y - 0.15), (13.0, y - 0.15), color=RED, width=1.3)
        c.arrow((13.0, y - 0.75), (5.6, y - 0.75), color=GREEN, width=1.3)
        c.text((9.3, y + 0.25), word, pos="center", color=RED)
        c.text((9.3, y - 1.2), back, pos="center", color=GREEN)
    c.view(0.1, 18.7, -0.1, 8.4)
