"""F6, Chapter 11, fig:irb-lab-moseley. The sheet of the lab: Q against the place, with three points as a start."""

from _f6_11 import FULL, GREY, Graph, INK, K, SOURCE, dot, figure, page, q_of, say


@figure("f6-11-lab-moseley-sheet", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Empty squared paper with the place from 18 to 48 on the lower axis and Q from 18 to 48 on the side. Three points are drawn: calcium at 20, manganese at 25 and zinc at 30.")
def sheet(c):
    page(c, FULL, 3.4)
    g = Graph(c, (1.1, 1.25, 13.1, 7.9), (18, 48), (18, 48))
    for v in range(18, 49):
        w = 0.8 if v % 10 == 0 else 0.4
        c.segment((g.x(v), 1.25), (g.x(v), 7.9), color="#D8DEE8", width=w)
        c.segment((1.1, g.y(v)), (13.1, g.y(v)), color="#D8DEE8", width=w)
    g.frame((20, 25, 30, 35, 40, 45), (20, 25, 30, 35, 40, 45), grid=False)
    for n, name in ((20, "calcium"), (25, "manganese"), (30, "zinc")):
        dot(c, *g.at(n, q_of(K[n])), r=0.11)
        say(c, g.x(n) + 0.25, g.y(q_of(K[n])) + 0.12, name, pos="right", color=SOURCE)
    say(c, 0.6, 8.2, "Q", color=GREY)
    say(c, 7.1, 0.4, "place N", color=GREY)
