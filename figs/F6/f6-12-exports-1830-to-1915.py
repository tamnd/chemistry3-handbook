"""F6, Chapter 12, fig:brd-exports. The saltpetre that left Chile, one dot for each printed number."""

from _f6_12 import FULL, GREY, OUT, SOURCE, Graph, dot, figure, page, say

EARLY, LATE = [y for y in OUT if 1900 <= y <= 1911], [1913, 1914, 1915]
assert len(EARLY) == 7 and round(OUT[1911] / OUT[1890], 2) == 2.45


@figure("f6-12-exports-1830-to-1915", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph from 1830 to 1917 with exports from 0 to 3 million tons a year. The dots of 1830 and 1850 lie on the line of zero. 1890 has 1.0, 1900 has 1.45, 1911 has 2.45 and 1913 has 2.74. Then comes a fall to 1.85 in 1914, and 2.03 in 1915. "
            "Thin lines join only the dots from 1900 on.")
def exports(c):
    page(c, FULL, 2.9)
    g = Graph(c, (1.0, 0.95, 13.1, 6.55), (1828, 1918), (0, 3))
    g.frame((0, 1, 2, 3), (1830, 1850, 1870, 1890, 1900, 1910))
    say(c, 0.05, 7.0, "million tons a year", pos="right", color=GREY)
    for group in (EARLY, LATE):
        c.path([(g.x(y), g.y(OUT[y])) for y in group], color=SOURCE, width=1.0)
    for y, v in OUT.items():
        dot(c, g.x(y), g.y(v), "source", 0.1)
    for y, words, dx, dy, pos in ((1830, "1830", 0.05, 0.35, "right"), (1850, "1850", 0, 0.35, "center"), (1890, "1.00", 0, 0.35, "center"), (1900, "1.45", 0, 0.38, "center"), (1911, "2.45 in 1911", -0.2, 0.1, "left"), (1913, "2.74 in 1913", 0, 0.38, "center"),
                                  (1914, "1.85", -0.18, -0.15, "left"), (1915, "2.03", 0.05, 0.36, "center")):
        say(c, g.x(y) + dx, g.y(OUT[y]) + dy, words, pos=pos, color=SOURCE)
    say(c, g.x(1870), g.y(0.55), ["no number", "in this table"], color=GREY)
