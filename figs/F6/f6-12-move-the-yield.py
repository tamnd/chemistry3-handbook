"""F6, Chapter 12, fig:brd-move-yield. The acres that the bread-eaters need, for three yields of an acre. The moving figure is
interactive/brd-move-the-yield."""

from _f6_12 import (
    EACH,
    FULL,
    GREY,
    GROWTH,
    INK,
    LAND,
    SOURCE,
    WHEAT,
    YIELD,
    Graph,
    P,
    dot,
    figure,
    page,
    say,
    year_of,
)

CASES = ((YIELD, 1931, INK, 2.0), (14.0, 1939, SOURCE, 1.3), (20.0, 1971, SOURCE, 1.3))


@figure("f6-12-move-the-yield", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph from 1898 to 1990 with acres from 0 to 400 million. Three rising lines show the land that the bread-eaters need, for 12.7, 14 and 20 bushels from an acre. A dashed line at 263 million acres is all the land. "
            "The lines meet it in 1931, 1939 and 1971.")
def move(c):
    page(c, FULL, 2.9)
    g = Graph(c, (1.3, 0.95, 13.1, 6.55), (1898, 1990), (0, 400))
    g.frame(range(0, 401, 100), (1898, 1910, 1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990))
    say(c, 0.05, 7.0, "acres that are needed, millions", pos="right", color=GREY)
    c.path([(g.x(1898), g.y(LAND)), (g.x(1990), g.y(LAND))], color=WHEAT, width=1.5, dash="dashed")
    say(c, g.x(1899), g.y(LAND) + 0.27, "all the land: 263", pos="right", color=WHEAT)
    for crop, year, colour, width in CASES:
        end = min(1990, 1898 + (year_of(crop=crop) - 1898) + 34)
        need = lambda t, crop=crop: P * EACH / crop * (1 + GROWTH) ** t
        c.path([(g.x(1898 + t), g.y(need(t))) for t in [k * (end - 1898) / 80 for k in range(81)] if need(t) <= 392], color=colour, width=width)
        when = year_of(crop=crop)
        assert round(when) == year or crop == YIELD and round(when, 1) == 1930.6
        dot(c, g.x(when), g.y(LAND), "computed", 0.1)
        c.segment((g.x(when), g.y(LAND)), (g.x(when), g.y(0)), color=colour, width=0.8, dash="dotted")
        say(c, g.x(when) + 0.12, 1.25, str(year), pos="right", color=colour)
    say(c, g.x(1949.5), g.y(338), "12.7 bushels", pos="left", color=INK)
    say(c, g.x(1968), g.y(343), "14 bushels", pos="right", color=SOURCE)
    say(c, g.x(1980), g.y(246), "20 bushels", pos="right", color=SOURCE)
