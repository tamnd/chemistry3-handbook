"""F6, Chapter 12, fig:brd-check-year. The same land with two rates of growth."""

from _f6_12 import (
    FULL,
    GREY,
    GROWTH,
    INK,
    LAND,
    SLIP,
    WHEAT,
    Graph,
    figure,
    page,
    say,
    year_of,
)

START = 183
assert abs(START * (1 + GROWTH) ** (year_of() - 1898) - LAND) < 1 and round(year_of(growth=0.02), 1) == 1916.3


@figure("f6-12-check-year", size=(0.85 * FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph from 1898 to 1935 with acres from 150 to 300 million. Two lines start at 183 in 1898. The lower one grows by 1.12 percent a year, the upper one by 2 percent. A dashed line stands at 263 million acres, all the land. "
            "The steeper line meets it much earlier.")
def years(c):
    page(c, 0.85 * FULL, 2.7)
    g = Graph(c, (1.3, 0.9, 11.1, 6.1), (1898, 1935), (150, 300))
    g.frame(range(150, 301, 50), (1898, 1905, 1910, 1915, 1920, 1925, 1930, 1935))
    say(c, 0.05, 6.5, "acres that are needed, millions", pos="right", color=GREY)
    c.path([(g.x(1898), g.y(LAND)), (g.x(1935), g.y(LAND))], color=WHEAT, width=1.5, dash="dashed")
    say(c, g.x(1898) + 0.15, g.y(LAND) + 0.27, "all the land: 263", pos="right", color=WHEAT)
    for rate, end, colour in ((GROWTH, 1935, INK), (0.02, 1922.5, SLIP)):
        n = [k * (end - 1898) / 60 for k in range(61)]
        c.path([(g.x(1898 + t), g.y(START * (1 + rate) ** t)) for t in n], color=colour, width=1.9)
    say(c, g.x(1911.2), g.y(268) + 0.78, "2 percent a year", pos="right", color=SLIP)
    say(c, g.x(1918), g.y(211), "1.12 percent a year", pos="right", color=INK)
