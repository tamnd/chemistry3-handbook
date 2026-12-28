"""T4, Chapter 2, fig:fed-check-who-pays. Two invented plants, and what one tonne of A must bring against the price of B."""

from _t4_02 import FULL, RIGHT, WRONG, figure, graph, page, says, words


@figure("t4-02-check-who-pays", size=(FULL, 2.9), kind="graph",
        alt="Two falling straight lines over the price of B from 0 to 100. The line of plant P is steep and goes from 160 to 60. The line of plant Q is flat and goes from 120 to 100. They cross at 50 and 110.")
def views(c):
    page(c, FULL, 2.9)
    f = graph(c, (2.2, 1.4, 9.6, 6.2), (0, 100), (0, 200), [0, 20, 40, 60, 80, 100], [0, 50, 100, 150, 200], "price of one tonne of B", "what one tonne of A must bring")
    c.path([f(0, 160), f(100, 60)], color=RIGHT, width=2.4)
    c.path([f(0, 120), f(100, 100)], color=WRONG, width=2.4, dash="dashed")
    words(c, 9.8, f(100, 60)[1], "P: 1.0 tonne of B", pos="right", colour=RIGHT)
    words(c, 9.8, f(100, 100)[1], "Q: 0.2 tonnes of B", pos="right", colour=WRONG)
    words(c, 9.8, f(100, 150)[1], ["B that comes with", "one tonne of A"], pos="right", colour="mutedtext")
    says(c, 13.4, 6.95, "invented numbers")
