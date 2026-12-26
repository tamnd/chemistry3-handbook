"""F6, Chapter 10, fig:dye-blue. Land under indigo in India, 1894-95 to 1914-15, from the official tables. The still picture of indigo-1897-to-1914."""

from _f6_10 import FULL, GREY, SLIP, SOURCE, YEAR, Graph, figure, page, say, short


@figure("f6-10-blue-of-1897", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Bars for 21 seasons, in thousand acres. 1688 in 1894-95, 1414, 1609 in 1896-97, 1339, 1010, 1027, 990, 791, 646, 707, 477, 384, 421, 394, 284, 289, 276, 267, 217, 173 and 148 in 1914-15. An orange line between the third and the "
            "fourth bar says: 1897, the works sells its indigo.")
def blue(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.35, 1.0, 13.35, 6.85), (1893.2, 1914.5), (0, 1800))
    g.frame(range(0, 1601, 200))
    for y in range(1894, 1915):
        v = YEAR[y][0] / 1000
        g.bar(y - 0.38, y + 0.38, v, SOURCE)
        if y in (1894, 1896, 1899, 1903, 1906, 1914):
            say(c, g.x(y) - (0.16 if y == 1896 else 0), g.y(v) + 0.23, f"{v:.0f}", color=SOURCE)
        if y % 2 == 0:
            say(c, g.x(y), 0.68, short(y), color=GREY)
    c.segment((g.x(1896.5), 1.0), (g.x(1896.5), 6.75), color=SLIP, width=1.4, dash="dashed")
    say(c, g.x(1896.7), 6.45, "1897: the works on the Rhine sells its indigo", pos="right", color=SLIP)
    say(c, 7.35, 0.2, "season; land in thousand acres", color=GREY)
