"""M1, Chapter 4, fig:stg-datalab-axes. Empty axes for the growth of the chains at 205 degrees Celsius."""

from _m1_04 import graph, page

from chb.figlib import FULL, figure


@figure("m1-04-datalab-axes", size=(FULL, 3.0), kind="graph",
        alt="Empty axes with a grid: the time from 0 to 5 hours, and the mean length from 0 to 250 units.")
def axes(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 5), (0, 250), (1.4, 1.25, 12.8, 6.7), range(6), range(0, 251, 50), "time at 205 °C, h", "mean length, units")
    for k in range(0, 50, 5):
        c.path([f(k / 10, 0), f(k / 10, 250)], color="light", width=0.4)
    for k in range(0, 250, 25):
        c.path([f(0, k), f(5, k)], color="light", width=0.4)
