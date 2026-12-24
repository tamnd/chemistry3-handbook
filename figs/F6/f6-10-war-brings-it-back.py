"""F6, Chapter 10, fig:dye-war. Land under indigo in India, 1912-13 to 1925-26, from the later editions of the official tables."""

from _f6_10 import FULL, GREY, SLIP, SOURCE, YEAR, Graph, figure, page, rect, say, short


@figure("f6-10-war-brings-it-back", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars for 14 seasons in thousand acres: 217, 173, 148 in 1914-15, 353, 770 in 1916-17, 711, 292, 248, 246, 335, 284, 180, 99 in 1924-25 and 135. A pale field covers the years of the war.")
def war(c):
    page(c, FULL, 2.7)
    g = Graph(c, (1.2, 1.0, 13.35, 6.1), (1911.5, 1925.5), (0, 850))
    rect(c, g.x(1914.1), 1.0, g.x(1918.35), 6.1, None, "#FBEFE3", 0)
    say(c, g.x(1914.2), 5.8, "the war", pos="right", color=SLIP)
    g.frame(range(0, 801, 200))
    for y in range(1912, 1926):
        v = YEAR[y][0] / 1000
        g.bar(y - 0.36, y + 0.36, v, SOURCE)
        say(c, g.x(y), g.y(v) + 0.23, f"{v:.0f}", color=SOURCE)
        say(c, g.x(y), 0.68, short(y), color=GREY)
    say(c, 7.2, 0.2, "season; land in thousand acres", color=GREY)
