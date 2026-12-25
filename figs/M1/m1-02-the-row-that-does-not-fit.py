"""M1, Chapter 2, fig:gnt-row. The lower part of the plot, with the row of 145 units as printed and as its own constant asks for."""

from _m1_02 import CHAIN, FULL, GREY, LONG, ODD, RIGHT, SMALL, Graph, bold, dot, figure, page, say, says

ASKED = ODD[1] * ODD[3]
assert round(ASKED) == 96 and round(ODD[2] / ODD[1], 2) == 0.46


@figure("m1-02-the-row-that-does-not-fit", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The lower part of the plot, up to 400 units and 260 millilitres per gram. Six full points lie along a line. At 145 units an open point stands at 66.5, below the line, and an arrow goes up from it to a green diamond at 96, on the line.")
def row(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.3, 1.05, 13.1, 6.75), (0, 400), (0, 260))
    g.frame(range(0, 251, 50), range(0, 401, 50))
    g.names("number of units $x$", "limiting viscosity number in mL/g")
    g.line([(0, 0), (390, 390 * 0.66)], CHAIN, 1.4)
    for r in LONG[:-1]:
        dot(c, g.x(r[1]), g.y(r[2]), 0.12, SMALL if r is ODD else CHAIN, r is not ODD, 1.8)
    x, low, high = g.x(145), g.y(ODD[2]), g.y(ASKED)
    c.arrow((x, low + 0.16), (x, high - 0.2), color=GREY, width=1.2)
    c.polygon([(x - 0.17, high), (x, high - 0.17), (x + 0.17, high), (x, high + 0.17)], color=RIGHT, fill="white", width=1.8)
    say(c, x + 0.3, low - 0.35, bold("66.5, as printed"), pos="right", color=SMALL)
    say(c, x - 0.3, high + 0.4, bold("96, from the printed constant"), pos="left", color=RIGHT)
    says(c, 13.1, 7.05, "measured")
