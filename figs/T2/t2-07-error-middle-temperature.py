"""T2, Chapter 7, fig:hxr-error-middle-temperature. The temperature of the cold stream against the size of the wall."""

from _t2_07 import COLD, FULL, HEAT, MARK, STILL, WRONG, co_flow, counter, cross, figure, graph, page, says, words


@figure("t2-07-error-middle-temperature", size=(FULL, 2.9), kind="graph",
        alt="The temperature of the cold water at its exit against the transfer units from 0 to 10. In co-flow it stops at 40 degrees. In counter-flow it passes 40 at one unit and "
            "reaches 56 at nine. A line at 40 degrees with the words 'the middle is the limit' is crossed out.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.5, 9.2, 6.0), (0, 10), (15, 63), [0, 1, 3, 5, 7, 9], [20, 30, 40, 50, 60], "transfer units N", "exit of the cold water in °C")
    c.path([g(0, 60), g(10, 60)], color=HEAT, width=1.2, dash="dashed")
    c.path([g(i / 20, 20 + 40 * counter(i / 20)) for i in range(201)], color=COLD, width=2.4)
    c.path([g(i / 20, 20 + 40 * co_flow(i / 20)) for i in range(201)], color=STILL, width=2.4)
    c.circle(g(1, 40), 0.1, fill=COLD, color=COLD, width=0.5, layer=MARK)
    words(c, 9.45, g(0, 60)[1] + 0.05, "hot water enters: 60 °C", pos="right", colour=HEAT)
    words(c, 9.45, g(0, 56)[1] - 0.15, "counter-flow", pos="right", colour=COLD)
    words(c, 9.45, g(0, 40)[1], "co-flow", pos="right", colour=STILL)
    words(c, *g(6.2, 33.5), "the middle is always the limit", colour=WRONG)
    cross(c, g(2.6, 0)[0], g(0, 33.5)[1])
    says(c, 13.2, 0.25, "computed")
