"""F6, Chapter 13, fig:nmt-problem-pipe. The height of the column against the strength, three invented points."""

from _f6_13 import FULL, GREY, INK, Graph, figure, page, rect, say

POINTS = ((2, 13.2), (4, 27.8), (8, 61.0))
WIDTH = 0.9 * FULL


@figure("f6-13-problem-mass-from-pressure", size=(WIDTH, 2.6), aspect="auto", kind="graph",
        alt="A graph of the height of the column in millimetres of water against the strength in grams per litre. Three points: 13.2 at 2, 27.8 at 4, 61.0 at 8. A dashed line goes through the origin and the first point. The second and the third "
            "point lie above it, the third one more.")
def graph(c):
    page(c, WIDTH, 2.6)
    g = Graph(c, (1.1, 1.2, 11.8, 5.9), (0, 9), (0, 70))
    g.frame(range(0, 71, 10), range(10))
    c.segment((g.x(0), g.y(0)), (g.x(9), g.y(9 * 6.6)), color=GREY, width=1.3, dash="dashed")
    for x, y in POINTS:
        rect(c, g.x(x) - 0.1, g.y(y) - 0.1, g.x(x) + 0.1, g.y(y) + 0.1, INK, INK, 0.4)
        say(c, g.x(x) - 0.25, g.y(y) + 0.25, f"{y}", pos="left")
    say(c, 1.1, 6.25, "height of the column in mm of water", pos="right", color=GREY)
    say(c, 11.8, 0.35, "strength of the solution in g/L", pos="left", color=GREY)
