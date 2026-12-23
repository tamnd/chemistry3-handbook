"""A2, Chapter 13, fig:wrg-sticks. Eight deviations of A and of B, with lines at the error of the tests."""

from _a2_13 import A, B, DEV_A, DEV_B, FULL, STRUT, Graph, figure, page


@figure("a2-13-sticks-of-two-suspects", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two panels with eight bars each. The bars of suspect A stay between minus 2.3 and 2.1. Six bars of suspect B are as "
            "short, the bar of carbon atom 3 goes up to 7.4 and the one of carbon atom 6 down to minus 8.2. Dashed lines stand at "
            "plus and minus 2.")
def sticks_of_two_suspects(c):
    page(c, FULL, 2.6)
    for j, (name, dev, ink, mean) in enumerate((("suspect A", DEV_A, A, "1.24"), ("suspect B", DEV_B, B, "2.73"))):
        x0 = 1.0 + 6.75 * j
        g = Graph(c, (x0, x0 + 5.5, 1.2, 5.5), (0.4, 8.6), (-10, 10), range(1, 9), (-10, -5, 0, 5, 10), "number of the carbon atom", foot=0)
        for k, d in enumerate(dev):
            g.bar(k + 1, d, ink, 0.38)
        for v in (-2, 2):
            c.segment(g.p(0.4, v), g.p(8.6, v), color="ink", width=0.8, dash="dashed")
        c.text((x0 + 2.75, 6.1), STRUT + f"{name}: mean of the sizes {mean} ppm", color=ink)
