"""T2, Chapter 7, fig:hxr-two-ways-through-one-pipe. Equal streams through the same wall, together and against each other."""

from _t2_07 import COLD, FULL, HEAT, figure, graph, lines, page, profile, says, words


@figure("t2-07-two-ways-through-one-pipe", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of temperature along a wall. Left, co-flow: the hot line falls from 60 and the cold line rises from 20, and both end near 40 degrees. "
            "Right, counter-flow: two parallel lines, the hot one from 60 to 30 degrees and the cold one from 50 at the same end to 20.")
def views(c):
    page(c, FULL, 3.0)
    for x, title, against in ((1.3, "together: co-flow", False), (8.0, "against each other: counter-flow", True)):
        g = graph(c, (x, 1.5, x + 5.2, 5.9), (0, 1), (0, 70), [0, 1], [0, 20, 40, 60], "share of the wall", "°C")
        words(c, x + 2.6, 7.1, title)
        pts = profile(60, 20, 1.0, 1.0, 3.0, against)
        lines(c, g, pts, against)
        end = pts[-1]
        if against:
            words(c, *_at(g(0.99, 32.5), 0, 0.42), "30 °C", colour=HEAT, pos="left")
            words(c, *_at(g(0.02, 48), 0, -0.55), "50 °C", colour=COLD, pos="right")
        else:
            words(c, *_at(g(0.98, end[1]), 0, 0.42), "40.1 °C", colour=HEAT, pos="left")
            words(c, *_at(g(0.98, end[2]), 0, -0.42), "39.9 °C", colour=COLD, pos="left")
    says(c, 13.2, 0.25, "computed")


def _at(p, dx, dy):
    return p[0] + dx, p[1] + dy
