"""M1, Chapter 3, fig:avg-check-strip. Four invented lines of a certificate, for the check."""

from _m1_03 import FULL, GREY, MASS, Graph, bold, figure, page, say, says, table

LINES = [(3, 0), (4, 30), (5, 70), (6, 100)]


@figure("m1-03-check-one-strip", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Left: a table with four lines. Below log M 3 there is 0 percent of the mass, below 4 there are 30, below 5 there are 70 and below 6 there are 100. Right: the same four points in a graph, joined by straight lines.")
def check(c):
    page(c, FULL, 2.1)
    table(c, 0.3, 4.75, (1.0, 1.7, 2.7), [["", bold("log M"), bold("percent below")]] + [[str(k + 1), str(a), str(b)] for k, (a, b) in enumerate(LINES)], h=0.74, align="lcc")
    g = Graph(c, (7.6, 1.05, 12.9, 4.75), (2.8, 6.2), (0, 108))
    g.frame([0, 50, 100], [3, 4, 5, 6])
    g.names("log M", "percent of the mass below")
    g.line(LINES, GREY, 1.0)
    for k, p in enumerate(LINES):
        c.circle((g.x(p[0]), g.y(p[1])), 0.1, n=18, color=MASS, fill=MASS, width=0.6)
        say(c, g.x(p[0]) + (0.2 if k < 3 else -0.2), g.y(p[1]) - (0.3 if k else -0.3), str(k + 1), color=MASS)
    says(c, 6.4, 0.3, "computed, invented numbers") if False else say(c, 0.3, 0.45, "The numbers are invented.", pos="right", color=GREY)
