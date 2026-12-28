"""E3, Chapter 12, fig:mbc-three-ways. One glucose, two pyruvates, and three ways from there."""

from _e3_12 import (
    ACID,
    ALCOHOL,
    CELL,
    FULL,
    SUGAR,
    WATER,
    arrow,
    atom,
    carbon,
    figure,
    page,
    panel,
    row,
    words,
)


@figure("e3-12-one-sugar-three-ways", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Left, six black dots in a row are glucose. An arrow leads to two rows of three dots, two pyruvates. From there three "
            "arrows go to the right. Above, two rows of three dots are lactic acid. In the middle, two rows of two dots are alcohol "
            "and two rings are carbon dioxide. Below, with oxygen, six rings are carbon dioxide.")
def one_sugar_three_ways(c):
    page(c, FULL, 3.3)
    words(c, 1.45, 5.35, "glucose", color=SUGAR)
    row(c, 1.45, 4.75, 6)
    arrow(c, (2.75, 4.75), (3.75, 4.75))
    words(c, 3.25, 5.15, "2 ATP", color=CELL)
    words(c, 4.7, 5.75, "two pyruvates", color="mutedtext")
    row(c, 4.7, 5.05, 3)
    row(c, 4.7, 4.45, 3)
    for y in (7.0, 4.75, 2.2):
        arrow(c, (5.4, 4.75 + 0.12 * (y - 4.75)), (9.0, y))
    panel(c, 9.15, 5.95, 13.3, 8.05, ACID)
    panel(c, 9.15, 3.55, 13.3, 5.75, ALCOHOL)
    panel(c, 9.15, 0.95, 13.3, 3.35, WATER)
    row(c, 10.6, 7.55, 3)
    row(c, 11.85, 7.55, 3)
    words(c, 11.22, 6.95, "2 lactic acid", color=ACID)
    words(c, 11.22, 6.35, "nothing leaves", color="mutedtext")
    row(c, 10.0, 5.3, 2)
    row(c, 11.0, 5.3, 2)
    for x in (12.1, 12.6):
        carbon(c, x, 5.3, True)
    words(c, 10.5, 4.7, "2 alcohol", color=ALCOHOL)
    atom(c, 12.35, 4.7, r"2\;CO_2")
    words(c, 11.22, 4.05, "a third leaves", color="mutedtext")
    for k in range(6):
        carbon(c, 10.3 + 0.37 * k, 2.95, True)
    atom(c, 11.22, 2.35, r"6\;CO_2 + 6\;H_2O")
    words(c, 11.22, 1.4, "about 28 more ATP", color=CELL)
    words(c, 4.75, 7.0, "hydrogen goes back to pyruvate", color=ACID)
    words(c, 4.0, 2.6, "with oxygen: all the hydrogen", color=WATER)
    words(c, 4.0, 2.15, "goes to the oxygen", color=WATER)
    words(c, 7.65, 5.02, "gas off, hydrogen on", color=ALCOHOL)
    words(c, 6.73, 0.45, "black dot: carbon in the liquid. ring: carbon in a gas", color="mutedtext")
