"""F6, Chapter 12, fig:brd-drops-to-tons. Nitrogen fixed as ammonia, 1914 to 1932, on a scale of tens."""

from _f6_12 import FULL, GREY, INK, SOURCE, Graph, dot, figure, math, page, say

FIRST = 30 * 365 * 14.0 / 17.0                           # tons of nitrogen in a year of 30 tons of ammonia a day
READ = ((1916, 100_000, "100,000"), (1919, 180_000, "180,000"), (1929, 1_000_000, "1 million, one firm"), (1932, 2_700_000, "2.7 million, the world"))
assert round(FIRST, -3) == 9000


@figure("f6-12-from-drops-to-tons", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph from 1912 to 1934 with tons of fixed nitrogen a year on a scale of tens, from 1000 to 10 million. A black square stands at 9000 in 1914. Blue dots stand at 100,000 in 1916, 180,000 in 1919, 1 million in 1929 for one firm, and 2.7 million in 1932 for the world.")
def tons(c):
    page(c, FULL, 2.7)
    g = Graph(c, (2.1, 0.95, 13.1, 6.05), (1912, 1934), (3, 7))
    g.frame([(3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1 million"), (7, "10 million")], (1914, 1916, 1919, 1925, 1929, 1932))
    say(c, 0.05, 6.5, "tons of nitrogen a year", pos="right", color=GREY)
    at = lambda y, v: (g.x(y), g.y(math.log10(v)))
    dot(c, *at(1914, FIRST), "computed", 0.11)
    say(c, at(1914, FIRST)[0] + 0.25, at(1914, FIRST)[1] - 0.05, "9000, computed", pos="right", color=INK)
    for y, v, words in READ:
        p = at(y, v)
        dot(c, *p, "source", 0.11)
        if y < 1925:
            say(c, p[0] + 0.25, p[1] - 0.1, words, pos="right", color=SOURCE)
        else:
            say(c, p[0] + 0.1, p[1] + 0.38, words, pos="left", color=SOURCE)
