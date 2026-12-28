"""T4, Chapter 2, fig:fed-cost-against-size. The cost of a plant against its size, and what each tonne must bear. On screen the interactive fed-cost-against-size."""

from _t4_02 import FULL, GREY, MARK, RIGHT, figure, graph, page, size_cost, words


@figure("t4-02-cost-against-size", size=(FULL, 3.1), kind="graph",
        alt="Two graphs for sizes from 1 to 10. On the left the cost of the plant: a dashed straight line up to 10, and a curve that reaches 1.52 at size 2 and 4 at size 10. On the right the cost for each tonne: "
            "100 percent at size 1, 76 at size 2 and 40 at size 10.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (0.9, 1.5, 6.0, 6.6), (0, 10), (0, 10), [0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8, 10], "size, small plant = 1", "cost of the plant, small = 1")
    c.path([g(0, 0), g(10, 10)], color=GREY, width=1.2, dash="dashed")
    words(c, *g(4.9, 7.7), ["in step", "with the size"], colour="mutedtext")
    c.path([g(10 * i / 100, size_cost(10 * i / 100)) for i in range(101)], color=RIGHT, width=2.4)
    words(c, *g(7.8, 2.4), "power 0.6", colour=RIGHT)
    h = graph(c, (8.2, 1.5, 13.2, 6.6), (0, 10), (0, 120), [0, 2, 4, 6, 8, 10], [0, 20, 40, 60, 80, 100], "size, small plant = 1", "cost for each tonne, in \\%")
    c.path([h(0.75 + 9.25 * i / 100, 100 * size_cost(0.75 + 9.25 * i / 100) / (0.75 + 9.25 * i / 100)) for i in range(101)], color=RIGHT, width=2.4)
    for s, dx, dy, pos in ((1, 0.25, 0.15, "right"), (2, 0.2, 0.2, "right"), (10, 0, 0.4, "center")):
        for f, v in ((g, size_cost(s)), (h, 100 * size_cost(s) / s)):
            c.circle(tuple(f(s, v)), 0.09, color="ink", width=0.8, fill="ink", layer=MARK)
        x, y = h(s, 100 * size_cost(s) / s)
        words(c, x + dx, y + dy, f"{100 * size_cost(s) / s:.0f}", pos=pos)
