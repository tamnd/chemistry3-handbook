"""E3, Chapter 9, fig:nos-ion-or-pocket. An ion goes through the wall of a taste cell, a sugar stays in a pocket outside."""

from _e3_09 import (
    FULL,
    GREY,
    SUGAR,
    WATER,
    channel,
    figure,
    hexagon,
    ion,
    page,
    panel,
    pocket,
    wall,
    words,
)


@figure("e3-09-ion-or-pocket", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Two pieces of the wall of a taste cell. Left, sodium ions go through a hole in a protein, and three plus signs are inside. "
            "Right, a sugar lies in a pocket of a protein and stays outside, and an arrow inside the cell says message.")
def two_ways(c):
    page(c, FULL, 2.5)
    for x, name in ((3.4, "a channel: the ion goes in"), (10.06, "a pocket: the guest stays out")):
        panel(c, x - 3.2, 0.15, x + 3.2, 5.6, GREY, 0.97)
        words(c, x, 5.98, name)
        words(c, x - 3.0, 5.2, "outside", "right", "mutedtext")
        words(c, x - 3.0, 0.5, "inside the cell", "right", "mutedtext")
    wall(c, 0.35, 6.45, 2.6, 0.5, gaps=((2.92, 3.88),))
    channel(c, 3.4, 2.6, 0.5, color=WATER)
    for x, y in ((2.2, 4.4), (3.4, 4.6), (4.7, 4.2), (3.4, 1.7), (4.4, 1.2)):
        ion(c, x, y, "Na^+", WATER, 0.3)
    c.path([(3.4, 4.2), (3.4, 2.2)], color=WATER, width=1.6, arrow="->")
    words(c, 5.15, 2.0, "charge comes in", color=WATER)
    wall(c, 7.0, 13.1, 2.6, 0.5, gaps=((9.41, 10.71),))
    x, y = pocket(c, 10.06, 2.6, 0.5)
    hexagon(c, x, y + 0.02, 0.23)
    for x, y in ((8.2, 4.4), (12.0, 4.5), (11.6, 3.7)):
        hexagon(c, x, y, 0.23)
    c.path([(10.06, 2.1), (10.06, 1.15)], color=SUGAR, width=1.6, arrow="->")
    words(c, 11.5, 1.6, "a message", color=SUGAR)
