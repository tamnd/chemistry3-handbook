"""E3, Chapter 7, fig:oil-opening. One bottle in January, in June and in September, and the oxygen it has taken up. Drawn as an idea."""

from _e3_07 import FULL, GREY, INK, RAD, bottle, dashed, figure, knee, lines, page, words


@figure("e3-07-opening-one-bottle", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Three equal bottles with yellow oil stand in a row, for January, June and September. Below them is a curve of the "
            "oxygen taken up. It stays near zero past June and rises steeply before September. The model curve is drawn as an idea.")
def one_bottle(c):
    page(c, FULL, 3.1)
    x0, x1, low, high = 1.6, 12.9, 0.95, 2.95
    places = (x0 + 0.5, x0 + 0.5 + 5 * 1.3, x0 + 0.5 + 8 * 1.3)
    for x, name in zip(places, ("January", "June", "September"), strict=True):
        bottle(c, x, 4.2, h=2.6, w=1.05, full=0.8)
        words(c, x, 7.35, name)
        dashed(c, (x, 4.1), (x, low))
    points = [(k / 50, knee(k / 50, 6.9, 0.02, 1.0, 0.25)) for k in range(0, 416)]
    top = points[-1][1]
    c.path([(x0 + 0.5 + 1.3 * t, low + (high - low) * v / top) for t, v in points], color=RAD, width=2.0)
    c.arrow((x0, low), (x1, low), color=INK)
    c.arrow((x0, low), (x0, high + 0.35), color=INK)
    lines(c, x0 - 0.8, 2.1, ("oxygen", "taken", "up"))
    words(c, x1, 0.45, "time", pos="left")
    words(c, 5.0, 1.75, "drawn as an idea", color="mutedtext")
    lines(c, 9.7, 2.75, ("the last", "good week"), color="mutedtext")
    c.arrow((9.9, 2.25), (10.35, 1.3), color=GREY)
