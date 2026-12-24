"""P6, Chapter 2, fig:bol-bars. The mean numbers of players from the full count, for three tables."""

from _p6_02 import FULL, bars, five_and_more, holding, page, words

from chb.figlib import figure


@figure("p6-02-bars-of-the-game", size=(FULL, 2.6), kind="graph",
        alt="Three sets of falling bars for ten players. With 10 squares: 4.74, 2.63, 1.39, 0.70, 0.33 and 0.22. "
            "With 20 squares: 3.10, 2.22, 1.56, 1.08, 0.73 and 1.31. With 30 squares: 2.31, 1.82, 1.43, 1.11, 0.86 "
            "and 2.48, where the last bar is for five and more.")
def f(c):
    page(c, FULL, 2.6)
    told = {10: [4.74, 2.63, 1.39, 0.70, 0.33, 0.22], 20: [3.10, 2.22, 1.56, 1.08, 0.73, 1.31], 30: [2.31, 1.82, 1.43, 1.11, 0.86, 2.48]}
    for i, squares in enumerate(told):
        row = five_and_more(holding(10, squares))
        assert [round(v, 2) for v in row] == told[squares]
        x = 0.45 + 4.45 * i
        bars(c, x, 1.4, row, 0.88, width=0.5, gap=0.15, names=("0", "1", "2", "3", "4", "5+"), tops=[f"{v:.2f}" for v in row])
        words(c, x + 1.9, 6.25, f"{squares} squares")
    words(c, 6.7, 0.5, "squares in hand")
