"""F6, Chapter 10, fig:dye-colour-rent. Problem: price and cost of an invented red dye by year."""

from _f6_10 import GREY, MADDER, SLIP, Graph, figure, page, say, tint

WIDTH = 0.95 * 5.3
PRICE, COST = (40, 38, 37, 36, 24, 15, 11, 9), 8


@figure("f6-10-problem-colour-rent", size=(WIDTH, 2.5), aspect="auto", kind="graph",
        alt="Price against year for years 1 to 8: 40, 38, 37, 36, 24, 15, 11, 9 crowns a kilogram. A level line shows the cost of 8 crowns. A dashed line between year 4 and year 5 says: the patent ends. The numbers are invented.")
def rent(c):
    page(c, WIDTH, 2.5)
    g = Graph(c, (1.0, 0.95, 12.5, 5.95), (0.4, 8.6), (0, 45))
    g.frame(range(0, 41, 10), range(1, 9))
    c.polygon([(g.x(k + 1), g.y(p)) for k, p in enumerate(PRICE)] + [(g.x(8), g.y(COST)), (g.x(1), g.y(COST))], color=None, fill=tint(MADDER, 0.9))
    c.path([(g.x(k + 1), g.y(p)) for k, p in enumerate(PRICE)], color=MADDER, width=1.8)
    for k, p in enumerate(PRICE):
        c.circle((g.x(k + 1), g.y(p)), 0.09, n=24, color=MADDER, fill=MADDER, width=0.4)
        say(c, g.x(k + 1) + 0.12, g.y(p) + 0.3, str(p), color=MADDER)
    c.segment((g.x(1), g.y(COST)), (g.x(8), g.y(COST)), color=GREY, width=1.8)
    say(c, g.x(1.05), g.y(COST) - 0.3, "cost, 8 crowns", pos="right", color=GREY)
    say(c, g.x(1.4), g.y(42.5), "price", color=MADDER, pos="right")
    c.segment((g.x(4.5), 0.95), (g.x(4.5), 5.8), color=SLIP, width=1.3, dash="dashed")
    say(c, g.x(4.6), 5.65, "the patent has ended", pos="right", color=SLIP)
    say(c, 6.7, 0.2, "year; crowns for one kilogram (invented)", color=GREY)
