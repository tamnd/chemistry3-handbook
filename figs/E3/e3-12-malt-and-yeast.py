"""E3, Chapter 12, fig:mbc-malt. From a grain that sprouts to alcohol and gas."""

from _e3_12 import (
    ALCOHOL,
    BACK,
    CELL,
    FULL,
    GREY,
    SUGAR,
    arrow,
    ball,
    figure,
    gas,
    hexagon,
    math,
    np,
    page,
    scissors,
    smooth,
    tint,
    words,
    yeast,
)


@figure("e3-12-malt-and-yeast", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four pictures in a row with arrows. A grain with a sprout and small roots makes enzymes. The enzymes cut a chain of "
            "hexagons. Single hexagons go to a yeast cell with a bud. The yeast gives balls of alcohol and rings of gas.")
def malt_and_yeast(c):
    page(c, FULL, 2.5)
    c.path([(1.75 + 1.0 * math.cos(t), 3.4 + 0.52 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 50)], color=SUGAR, fill=tint(SUGAR, 0.55), width=1.4)
    c.segment((0.95, 3.4), (2.5, 3.4), color=SUGAR, width=1.0)
    c.path(smooth([(2.65, 3.6), (2.95, 3.9), (2.9, 4.4), (3.1, 4.8)]), color=CELL, width=2.4)
    for u in (-0.3, 0, 0.3):
        c.path(smooth([(0.8, 3.35), (0.5, 3.1 + 0.5 * u), (0.3, 2.95 + u)]), color=GREY, width=1.1)
    words(c, 1.75, 5.7, "a sprouting grain")
    words(c, 1.75, 0.6, "makes enzymes")
    arrow(c, (3.15, 3.4), (3.95, 3.4))
    words(c, 5.45, 5.7, "the enzymes")
    for k in range(4):
        if k:
            c.segment((4.45 + 0.64 * (k - 1), 3.8), (4.45 + 0.64 * k, 3.8), color=SUGAR, width=1.4, layer=BACK)
        hexagon(c, 4.45 + 0.64 * k, 3.8, 0.25)
    scissors(c, 5.41, 4.25, 0.24, 270)
    for x, y in ((4.6, 2.7), (5.35, 2.3), (6.1, 2.75)):
        hexagon(c, x, y, 0.25)
    words(c, 5.45, 0.6, "cut starch into sugar")
    arrow(c, (6.9, 3.4), (7.7, 3.4))
    words(c, 9.0, 5.7, "the yeast")
    yeast(c, 8.9, 3.35, 0.75)
    words(c, 9.0, 0.6, "takes the sugar")
    arrow(c, (10.1, 3.4), (10.9, 3.4))
    words(c, 12.15, 5.7, "what it leaves")
    for x, y in ((11.5, 4.7), (12.2, 4.4), (12.8, 4.8)):
        gas(c, x, y, 0.17)
    words(c, 12.15, 3.85, "gas", color="mutedtext")
    for x, y in ((11.5, 2.8), (12.2, 3.05), (12.8, 2.75)):
        ball(c, x, y, ALCOHOL, 0.17)
    words(c, 12.15, 2.15, "alcohol", color=ALCOHOL)
    words(c, 12.15, 0.6, "one for one")
