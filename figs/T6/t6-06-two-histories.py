"""T6, Chapter 6, fig:rwy-two-histories. Two vessels on both sides of the edge: one settles, the other one goes away."""

from _t6 import MADE, REMOVED, page, plot, says, words
from _t6_06 import EDGE, history

from chb.figlib import FULL, figure


@figure("t6-06-two-histories", size=(FULL, 3.0), kind="graph",
        alt="A graph of temperature against time without numbers on the axes. Two curves start together and stay together for a "
            "long time. The lower one bends over and stays flat. The upper one creeps along nearly flat and then turns up and goes "
            "off the graph.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.4, 9.2, 6.2), (0, 10), (0, 4), (), (), "time", "temperature above the wall")
    a = history(0.97 * EDGE, end=10, stop=4)
    b = history(1.03 * EDGE, end=10, stop=4)
    c.path([at(t, x) for t, x in a[::12]], color=REMOVED, width=2.4)
    c.path([at(t, x) for t, x in b[::12]] + [at(*b[-1])], color=MADE, width=2.4)
    words(c, at(9.0, 0)[0], at(0, 0.4)[1], "a little below the edge", colour=REMOVED, pos="left")
    words(c, at(7.6, 0)[0], at(0, 3.2)[1], "a little above it", colour=MADE, pos="left")
    words(c, 9.7, 4.6, ["The two vessels", "differ by six", "percent."], pos="right", gap=0)
    words(c, 9.7, 2.9, ["For a long time", "nobody can tell", "them apart."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, nothing is used up in the model")
