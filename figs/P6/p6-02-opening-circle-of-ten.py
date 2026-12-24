"""P6, Chapter 2, fig:bol-opening. Ten players at the start and after 200 draws."""

from _p6_02 import FULL, arrow, page, play, table, words

from chb.figlib import figure


@figure("p6-02-opening-circle-of-ten", size=(FULL, 2.75), kind="drawing",
        alt="Two circles of ten numbered players. At the start each player has three squares. After 200 draws the "
            "players have 8, 2, 0, 9, 9, 1, 1, 0, 0 and 0 squares.")
def f(c):
    page(c, FULL, 2.75)
    game = play(7, 200)
    end = game[-1]
    assert end == (8, 2, 0, 9, 9, 1, 1, 0, 0, 0) and sum(sorted(end)[-3:]) == 26 and end.count(0) == 4
    for x, squares, s in ((3.2, game[0], "At the start"), (10.2, end, "After 200 draws")):
        table(c, x, 3.65, squares, r=1.6, out=0.8)
        words(c, x, 3.65, s)
    arrow(c, (6.35, 3.65), (7.05, 3.65), width=1.4)
