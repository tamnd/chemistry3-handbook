"""P6, Chapter 13, fig:nei-play. The still picture of the moving figure: the game at three temperatures."""

from _p6_13 import FULL, GAMES, GREY, SMALL, START, page, play, sheet, words
from chb.figlib import figure


@figure("p6-13-play-the-grid", size=(FULL, 3.5), kind="drawing",
        alt="Sixteen squares after 0, 1, 2, 5, 10 and 20 rounds in three rows. All rows begin with the same mixed grid. At kT = 1.5 "
            "the squares soon agree. At 2.232, the die, most of them agree. At 5 the grid stays mixed.")
def f(c):
    page(c, FULL, 3.5)
    a = 0.42
    seen = (0, 1, 2, 5, 10, 20)
    for r, (t, name) in enumerate(((1.5, "cold"), (2.232, "the die"), (5.0, "warm"))):
        y = 5.55 - 2.3 * r
        words(c, 0.2, y + 1.2, f"$kT = {t:g}$", pos="right", size=SMALL)
        words(c, 0.2, y + 0.65, name, pos="right", color=GREY, size=SMALL)
        states = play(t, 20, GAMES[t], START)
        for i, n in enumerate(seen):
            sheet(c, 2.15 + 1.92 * i, y, a, states[n])
    for i, n in enumerate(seen):
        words(c, 2.15 + 1.92 * i + 2 * a, 7.75, f"round {n}", size=SMALL, color=GREY)
