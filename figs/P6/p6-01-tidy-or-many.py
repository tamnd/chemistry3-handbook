"""P6, Chapter 1, fig:thr-tidy-or-many. Three boards of sixteen fields with eight marks, with the rule and the number of boards that obey it."""

import itertools

from _p6_01 import FULL, GREY, MANY, page, square, ways, words

from chb.figlib import figure


@figure("p6-01-tidy-or-many", size=(FULL, 2.45), kind="drawing",
        alt="Three boards of four by four fields with eight marks each. The first has its marks in the two upper "
            "rows; its rule is eight marks anywhere, with 12 870 ways. The second has two marks in each row, with "
            "1296 ways. The third has two in each row and two in each column, with 90 ways, and it looks messy.")
def f(c):
    page(c, FULL, 2.45)
    rows = list(itertools.combinations(range(4), 2))
    all_boards = list(itertools.product(rows, repeat=4))
    latin = [b for b in all_boards if all(sum(col in r for r in b) == 2 for col in range(4))]
    assert (ways(8, 8), len(all_boards), len(latin)) == (12870, 1296, 90)
    boards = (((0, 1, 2, 3), (0, 1, 2, 3), (), ()), ((0, 1), (0, 1), (1, 2), (0, 1)), ((0, 1), (1, 3), (0, 2), (2, 3)))
    assert boards[1] in all_boards and boards[2] in latin and all(sum(map(len, b)) == 8 for b in boards)
    for i, (b, rule, extra, n) in enumerate(zip(boards, ("eight marks", "two in each row", "two in each row"),
                                                ("anywhere", "", "and in each column"), ("12 870 ways", "1296 ways", "90 ways"))):
        x0 = 1.1 + 4.4 * i
        for r in range(4):
            for col in range(4):
                square(c, x0 + 0.6 * col, 5.3 - 0.6 * r, col in b[r], a=0.6)
        words(c, x0 + 1.2, 2.9, rule)
        words(c, x0 + 1.2, 2.4, extra)
        words(c, x0 + 1.2, 1.6, n, color=MANY)
    words(c, 6.7, 0.6, "each board by itself: one way", color=GREY)
