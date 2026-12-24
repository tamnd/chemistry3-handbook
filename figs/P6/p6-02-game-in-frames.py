"""P6, Chapter 2, fig:bol-game-in-frames. Four moments of the game. The moving figure has every draw."""

from _p6_02 import FULL, columns, page, play, words

from chb.figlib import figure


@figure("p6-02-game-in-frames", size=(FULL, 2.5), kind="drawing",
        alt="Four pictures of ten players side by side, each with a column of squares. At the start all columns "
            "have three squares. After 10, 50 and 200 draws they are more and more uneven.")
def f(c):
    page(c, FULL, 2.5)
    game = play(7, 200)
    assert game[10].count(0) == 1 and (min(game[50]), max(game[50]), max(game[200])) == (0, 8, 9)
    for i, t in enumerate((0, 10, 50, 200)):
        x, y = (0.5, 7.2)[i % 2], (3.7, 0.75)[i // 2]
        columns(c, x, y, game[t], step=0.42, a=0.2)
        words(c, x + 4.35, y + 1.2, ("start", "10 draws", "50 draws", "200 draws")[i], pos="right")
