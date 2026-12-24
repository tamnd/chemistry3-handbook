"""F5, Chapter 10: three rows of thirty throws. One is made up, one comes from the good dice, and one from the wheel."""

from _f5_10 import Dice, page, rule, says

from chb.figlib import FULL, figure

MADE_UP = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0]


@figure("f5-10-true-coin-or-rule", size=(FULL, 1.55), kind="drawing",
        alt="Three rows, A, B and C, with thirty squares each, black for 1 and white for 0. Row A has nowhere more than two equal squares side by "
            "side. Row B has several pieces of three and four equal squares. In row C black and white take turns from the first square to the last.")
def rows(c):
    page(c, FULL, 1.55)
    dice = Dice(10)
    good = [int(dice.next() < 0.5) for _ in range(30)]
    ring, _ = rule(7, 5, 3, 16)
    wheel = [(ring * 2)[i] % 2 for i in range(30)]
    assert good[:10] == [0, 1, 1, 0, 1, 1, 0, 0, 0, 0] and wheel == [1, 0] * 15 and len(MADE_UP) == 30
    for i, (name, row) in enumerate((("A", MADE_UP), ("B", good), ("C", wheel))):
        y = 2.7 - 1.15 * i
        says(c, 0.25, y + 0.2, f"Row {name}")
        for j, one in enumerate(row):
            x = 1.5 + 0.395 * j
            c.polygon([(x, y), (x + 0.34, y), (x + 0.34, y + 0.4), (x, y + 0.4)], color="ink", width=0.7, fill="#1F2937" if one else "white")
