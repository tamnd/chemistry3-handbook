"""T2, Chapter 7, fig:hxr-effectiveness-curves. The effectiveness against the transfer units in both directions."""

from _t2_07 import COLD, FULL, MARK, STILL, co_flow, counter, figure, graph, page, says, words


@figure("t2-07-effectiveness-curves", size=(FULL, 3.4), kind="graph",
        alt="Four curves of the effectiveness against 0 to 10 transfer units. Counter-flow with streams 1 to 2 climbs fastest to 1. Counter-flow with equal streams reaches 0.5 at 1, 0.75 at 3 "
            "and 0.9 at 9. Co-flow with streams 1 to 2 stops at 0.67, and with equal streams at 0.5.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.5, 1.6, 9.2, 7.4), (0, 10), (0, 1), [0, 1, 3, 5, 7, 9], [0, 0.25, 0.5, 0.75, 1], "transfer units N", "effectiveness E")
    for f, r, ink, dash in ((counter, 0.5, COLD, "dashed"), (counter, 1.0, COLD, "solid"), (co_flow, 0.5, STILL, "dashed"), (co_flow, 1.0, STILL, "solid")):
        c.path([g(i / 20, f(i / 20, r)) for i in range(201)], color=ink, width=2.2, dash=dash)
    for n in (1, 3, 9):
        c.circle(g(n, counter(n)), 0.1, fill=COLD, color=COLD, width=0.5, layer=MARK)
    words(c, 9.45, g(0, 0.985)[1], "counter-flow, 1 to 2", pos="right", colour=COLD)
    words(c, 9.45, g(0, 0.90)[1], "counter-flow, equal", pos="right", colour=COLD)
    words(c, 9.45, g(0, 0.667)[1], "co-flow, 1 to 2", pos="right", colour=STILL)
    words(c, 9.45, g(0, 0.5)[1], "co-flow, equal", pos="right", colour=STILL)
    for n, w in ((1, "0.50"), (3, "0.75"), (9, "0.90")):
        p = g(n, counter(n))
        words(c, p[0] + 0.15, p[1] - 0.33, w, pos="right", colour=COLD)
    says(c, 13.2, 0.25, "computed")
