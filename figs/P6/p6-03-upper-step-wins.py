"""P6, Chapter 3, fig:prt-upper-wins. The shares of one state below and of five states above."""

from _p6_03 import FACTOR, FULL, GREY, MANY, exp, graph, log, page, words

from chb.figlib import figure


@figure("p6-03-upper-step-wins", size=(FULL, 2.8), kind="graph",
        alt="Two shares against kT divided by the gap, from 0 to 3. The lower level falls from one towards one "
            "sixth, a full line. The upper level with five states climbs from zero towards five sixths, a line of "
            "dashes. They cross at one half where kT is 0.62 of the gap.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.4, 1.35, 10.6, 6.0), (0, 3), (0, 1.03), (0, 1, 2, 3), (0, 0.5, 1), "$kT$ / gap", "share of the level")
    up = lambda t: 5 * exp(-1 / t) / (1 + 5 * exp(-1 / t)) if t > 0.02 else 0.0
    cross = 1 / log(5)
    assert round(cross, 2) == 0.62 and abs(up(cross) - 0.5) < 1e-12 and round(up(1), 3) == 0.648
    f.curve(lambda t: 1 - up(t), 0, 3, color=FACTOR, width=1.5)
    f.curve(up, 0, 3, color=MANY, width=1.5, dash="dashed")
    c.segment(f(cross, 0), f(cross, 0.5), color=GREY, width=0.8, dash="dotted")
    c.point(f(cross, 0.5), None)
    words(c, f(cross, 0)[0] + 0.12, f(0, 0.07)[1], "0.62", pos="right", color=GREY)
    words(c, 10.8, f(3, up(3))[1], "five states", pos="right", color=MANY)
    words(c, 10.8, f(3, 1 - up(3))[1], "one state", pos="right", color=FACTOR)
