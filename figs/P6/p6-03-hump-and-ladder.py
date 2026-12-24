"""P6, Chapter 3, fig:prt-hump-and-ladder. The heat capacities of two states and of a ladder with the same step."""

from _p6_03 import FACTOR, FULL, GREY, MANY, equal_steps, graph, page, two_states, words

from chb.figlib import figure


@figure("p6-03-hump-and-ladder", size=(FULL, 2.8), kind="graph",
        alt="Two heat capacities in R against kT divided by the step, from 0 to 2. Up to 0.2 the curves are one. "
            "Then the ladder, a dashed line, climbs on towards one. The two states, a full line, turn round at "
            "0.44 and come down.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.4, 1.35, 10.3, 6.0), (0, 2), (0, 1.05), (0, 0.5, 1, 1.5, 2), (0, 0.5, 1), "$kT$ / step", "heat capacity / $R$")
    two = lambda t: two_states(1 / t)[2] if t > 0.02 else 0.0
    ladder = lambda t: equal_steps(1 / t)[2] if t > 0.02 else 0.0
    assert ladder(0.2) / two(0.2) < 1.03 and ladder(2) > 0.97
    c.segment(f(0, 1), f(2, 1), color=GREY, width=0.8, dash="dotted")
    f.curve(ladder, 0, 2, color=MANY, width=1.5, dash="dashed", n=300)
    f.curve(two, 0, 2, color=FACTOR, width=1.5, n=300)
    words(c, 10.5, f(0, ladder(2))[1] - 0.1, "endless ladder", pos="right", color=MANY)
    words(c, 10.5, f(0, two(2))[1], "two states", pos="right", color=FACTOR)
    words(c, f(0.24, 0)[0], f(0, 0.12)[1], "the same foot", pos="right", color=GREY)
