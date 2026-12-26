"""O3, Chapter 8, fig:kie-swing. The square of the time against the number of coins, a calculated example and an empty field."""

from _o3_08 import FULL, GREY, HEAVY, curve, dot, figure, graph, page, say
def rule(n):
    return (n + 0.5) / 1.5


@figure("o3-08-lab-swing-against-mass", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="On the left a calculated example. The square of the time is 0.33, 1, 1.67, 2.33 and 3 for 0, 1, 2, 3 and 4 coins. The points lie on a "
            "line that meets the axis at minus one half. On the right the same axes without points.")
def swing_squared(c):
    page(c, FULL, 2.6)
    for x, t in ((0.9, "calculated"), (7.7, "your points")):
        f = graph(c, (x, 1.1, x + 5.5, 5.4), (-1, 4.5), (0, 3.5), "number of coins", "square of the time (1 coin = 1)" if x < 2 else "", [-1, 0, 1, 2, 3, 4], [0, 1, 2, 3])
        c.segment(tuple(f(0, 0)), tuple(f(0, 3.5)), color=GREY, width=0.9)
        say(c, x + 1.55, 5.05, t, "mutedtext", "right")
        if x < 2:
            curve(c, f, rule, -0.5, 4.4, n=2)
            for n in range(5):
                dot(c, f, n, rule(n), colour="accent", hollow=True)
            dot(c, f, -0.5, 0, colour=HEAVY)
            p = f(0.7, 0.32)
            c.arrow((p[0], p[1]), (f(-0.5, 0)[0] + 0.14, f(0, 0)[1] + 0.08), color="ink", width=0.8)
            say(c, p[0] + 0.08, p[1], "the ruler: half a coin", HEAVY, "right")
