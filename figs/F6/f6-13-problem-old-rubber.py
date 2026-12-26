"""F6, Chapter 13, fig:nmt-problem-old. The pressure of two rubber solutions over twenty days, invented numbers."""

from _f6_13 import FULL, GREY, MARK, PIECE, Graph, bold, figure, page, rect, say

A, B = ((0, 25), (5, 37), (10, 50), (20, 75)), ((0, 25), (5, 20), (10, 15), (20, 10))
WIDTH = 0.9 * FULL


@figure("f6-13-problem-old-rubber", size=(WIDTH, 2.5), aspect="auto", kind="graph",
        alt="A graph of the osmotic pressure in pascals against the time in days. Both glasses begin at 25 pascals. Glass A rises over 37 and 50 to 75 on day 20. Glass B falls over 20 and 15 to 10.")
def graph(c):
    page(c, WIDTH, 2.5)
    g = Graph(c, (1.1, 1.2, 10.9, 5.6), (0, 21), (0, 80))
    g.frame(range(0, 81, 20), (0, 5, 10, 15, 20))
    for name, pts, col, dash in (("A", A, MARK, "solid"), ("B", B, PIECE, "dashed")):
        c.path([(g.x(x), g.y(y)) for x, y in pts], color=col, width=1.6, dash=dash)
        for x, y in pts:
            if name == "A":
                rect(c, g.x(x) - 0.1, g.y(y) - 0.1, g.x(x) + 0.1, g.y(y) + 0.1, col, col, 0.4)
            else:
                c.circle((g.x(x), g.y(y)), 0.1, n=20, color=col, fill="white" if x else col, width=1.3)
        say(c, g.x(20) + 0.45, g.y(pts[-1][1]), bold(f"glass {name}"), pos="right", color=col)
    say(c, 1.1, 5.95, "pressure in Pa", pos="right", color=GREY)
    say(c, 10.9, 0.35, "time in days", pos="left", color=GREY)
