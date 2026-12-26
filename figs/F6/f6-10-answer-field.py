"""F6, Chapter 10, fig:dye-answer-field. What one beegah of indigo leaves, against the price of a bundle, for the second land of question 3646."""

from _f6_10 import BLUE, GREY, INK, RICE, SLIP, Graph, dot, figure, page, say

WIDTH = 0.9 * 5.3
Y, COST, GRAIN, NOW = 10, 3 + 14 / 16, 10 + 7 / 16, 0.20
left = lambda p: Y * p - COST
ZERO, SAME = COST / Y, (COST + GRAIN) / Y
assert (round(ZERO, 2), round(SAME, 2), left(NOW)) == (0.39, 1.43, -1.875)


@figure("f6-10-answer-field", size=(WIDTH, 2.6), aspect="auto", kind="graph",
        alt="A straight line of what is left in rupees against the price of a bundle in rupees. It starts at minus 3.88, crosses zero at 0.39 and meets the level line of rice, 10.44, at 1.43. The price of 1860, 0.20, lies at minus 1.88, on the left of the zero.")
def field(c):
    page(c, WIDTH, 2.6)
    g = Graph(c, (1.2, 0.95, 11.9, 6.3), (0, 1.6), (-4.5, 13))
    g.frame([(v, f"$-${-v}" if v < 0 else str(v)) for v in range(-4, 13, 2)], [(k / 5, f"{k / 5:.1f}") for k in range(9)])
    c.segment((1.2, g.y(0)), (11.9, g.y(0)), color=INK, width=1.0)
    c.segment((1.2, g.y(GRAIN)), (11.9, g.y(GRAIN)), color=RICE, width=1.6)
    say(c, g.x(0.03), g.y(GRAIN) + 0.27, "rice leaves 10.44", pos="right", color=RICE)
    c.segment((g.x(0), g.y(left(0))), (g.x(1.6), g.y(left(1.6))), color=BLUE, width=2.0)
    say(c, g.x(1.0), g.y(4.4), "indigo", color=BLUE, pos="right", size="small")
    c.circle((g.x(NOW), g.y(left(NOW))), 0.11, n=24, color=SLIP, fill=SLIP, width=0.6)
    say(c, g.x(NOW) + 0.25, g.y(left(NOW)) - 0.15, "price of 1860, 0.20", pos="right", color=SLIP)
    dot(c, g.x(ZERO), g.y(0), "computed")
    say(c, g.x(ZERO) - 0.12, g.y(0) + 0.3, "0.39", pos="left")
    dot(c, g.x(SAME), g.y(GRAIN), "computed")
    say(c, g.x(SAME) - 0.12, g.y(GRAIN) + 0.3, "1.43", pos="left")
    say(c, 6.55, 0.2, "price of one bundle in rupees; what one beegah leaves in rupees", color=GREY)
