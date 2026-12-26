"""F6, Chapter 12, fig:brd-check-desert. The early exports on a scale of tens, with the years that the table leaves out."""

from _f6_12 import FULL, GREY, OUT, SOURCE, Graph, dot, figure, math, page, rect, say

lg = lambda y: math.log10(OUT[y] * 1e6)
assert [round(OUT[y] * 1e6) for y in (1830, 1850, 1890)] == [1000, 25000, 1000000]


@figure("f6-12-check-desert", size=(0.85 * FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph from 1825 to 1905. The scale of the exports goes in steps of ten from 1000 to 10 million tons. Dots stand at 1000 in 1830, 25,000 in 1850, 1 million in 1890 and 1.45 million in 1900. A line joins the last three dots. "
            "Between 1850 and 1890 is a grey band with a question mark.")
def desert(c):
    page(c, 0.85 * FULL, 2.6)
    g = Graph(c, (2.1, 0.9, 11.1, 5.85), (1825, 1905), (2.7, 7))
    rect(c, g.x(1850) + 0.25, g.r[1], g.x(1890) - 0.25, g.r[3], None, "#ECEEF1", 0)
    g.frame([(3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1 million"), (7, "10 million")], (1830, 1850, 1870, 1890, 1900))
    say(c, 0.05, 6.28, "tons a year", pos="right", color=GREY)
    c.path([(g.x(y), g.y(lg(y))) for y in (1890, 1900, 1902, 1904)], color=SOURCE, width=1.3)
    for y in (1830, 1850, 1890, 1900, 1902, 1904):
        dot(c, g.x(y), g.y(lg(y)), "source", 0.1)
    say(c, g.x(1870), g.y(5.1), "?", color=GREY, size="Large")
