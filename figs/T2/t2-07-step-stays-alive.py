"""T2, Chapter 7, fig:hxr-step-stays-alive. The step between two equal streams along a wall of three transfer units."""

from _t2_07 import BACK, COLD, FULL, STILL, figure, graph, page, profile, says, tint, words


@figure("t2-07-step-stays-alive", size=(FULL, 2.8), kind="graph",
        alt="One graph of the step in kelvin along the wall. In co-flow it falls from 40 in a steep curve to nearly nothing. In counter-flow it is a flat line at 10. "
            "The two cross at a quarter of the wall.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.4, 1.5, 9.4, 5.9), (0, 1), (0, 42), [0, 0.25, 0.5, 0.75, 1], [0, 10, 20, 30, 40], "share of the wall", "step in K")
    one = [(p[0], p[1] - p[2]) for p in profile(60, 20, 1, 1, 3.0, False)]
    two = [(p[0], p[1] - p[2]) for p in profile(60, 20, 1, 1, 3.0, True)]
    c.path([g(0, 0), *[g(*p) for p in two], g(1, 0)], closed=True, color=None, fill=tint(COLD, 0.88), layer=BACK)
    c.path([g(*p) for p in one], color=STILL, width=2.2, dash="dashed")
    c.path([g(*p) for p in two], color=COLD, width=2.4)
    words(c, 9.7, g(1, 10)[1], ["counter-flow:", "small, but alive", "from end to end"], pos="right", colour=COLD)
    words(c, 4.0, 5.2, ["co-flow: large at first,", "and dead after half the wall"], pos="right", colour=STILL)
    says(c, 13.2, 0.25, "computed")
