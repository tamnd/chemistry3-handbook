"""P6, Chapter 2, fig:bol-lab-sheet. The sheet for ten notes, with the first line filled in."""

from _p6_02 import FULL, GREY, SMALL, WAY, page, play, words

from chb.figlib import figure


@figure("p6-02-lab-sheet-game", size=(FULL, 3.3), kind="drawing",
        alt="A table with ten lines for the draws 200, 220 and so on to 380, and columns for the players with 0, "
            "1, 2, 3, 4 and more squares. The first line has 4, 2, 1, 0, 0 and 3 as an example. Under the lines "
            "are places for the sum and the mean.")
def f(c):
    page(c, FULL, 3.3)
    end = play(7, 200)[-1]
    note = [sum(s == j for s in end) for j in range(5)] + [sum(s > 4 for s in end)]
    assert note == [4, 2, 1, 0, 0, 3]
    xs = [0.4, 3.0] + [3.0 + 1.6 * (j + 1) for j in range(6)]
    ys = [7.6 - 0.55 * i for i in range(14)]
    for i, y in enumerate(ys):
        c.segment((xs[0], y), (xs[-1], y), width=1.0 if i in (0, 1, 11, 13) else 0.5, color="ink" if i in (0, 1, 11, 13) else GREY)
    for x in xs:
        c.segment((x, ys[0]), (x, ys[-1]), width=0.6, color=GREY)
    heads = ["after draw", "none", "1", "2", "3", "4", "5 and more"]
    for j, s in enumerate(heads):
        words(c, (xs[j] + xs[j + 1]) / 2, ys[0] - 0.28, s, size=SMALL)
    for i in range(12):
        words(c, 1.7, ys[i + 1] - 0.28, ([str(200 + 20 * k) for k in range(10)] + ["sum", "mean"])[i], size=SMALL)
    for j, n in enumerate(note):
        words(c, (xs[j + 1] + xs[j + 2]) / 2, ys[1] - 0.28, str(n), color=WAY)
