"""T1, Chapter 10, Section 8. The wrong idea: the level as a copy of the inflow. Beside it the content as it is."""

from _t1_10 import FULL, GREY, IN, OUT, WATER, cross, curve, figure, page, panel, plot, poly, words

H = 2.7


@figure("t1-10-error-level-copies-flow", size=(FULL, H), kind="graph",
        alt="Three graphs against time. In the first one the inflow falls evenly and stays above the flat outflow. In the second one, crossed out, the level falls just like the inflow. In the third one, the right one, the level rises, more slowly at the end.")
def way(c):
    page(c, FULL, H)
    names = ("the flows", "the level, copied", "the level")
    for k, name in enumerate(names):
        x0 = 0.1 + 4.5 * k
        panel(c, x0, 0.1, x0 + 4.25, 6.7, name)
        at = plot(c, (x0 + 0.6, 1.1, x0 + 3.6, 4.6), (0, 10), (0, 10), (), (), "time", "flow" if k == 0 else "level")
        if k == 0:
            poly(c, at, [(0, 9), (10, 5)], IN)
            poly(c, at, [(0, 3.5), (10, 3.5)], OUT, dash="dashed")
            words(c, at(6, 0)[0], at(0, 8)[1], "in", colour=IN)
            words(c, at(6, 0)[0], at(0, 2.5)[1], "out", colour=OUT)
        elif k == 1:
            poly(c, at, [(0, 9), (10, 5)], GREY)
            cross(c, *at(1.5, 1), *at(8.5, 9.5))
        else:
            curve(c, at, lambda t: 1.5 + 0.2 * (5.5 * t - 0.2 * t * t), 0, 10, WATER, width=1.8)
