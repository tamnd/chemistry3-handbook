"""T6, Chapter 2, fig:rfd-try-second-order. 1/c of the same fourteen readings, and the line of the second-order fit to all of them."""

from _t6 import mol, page, plot, says, words
from _t6_02 import ALL, TWO, fit, line, readings, same

from chb.figlib import FULL, figure


@figure("t6-02-try-second-order", size=(FULL, 3.3), kind="graph",
        alt="One over the concentration against time from 0 to 200 minutes. All fourteen rings lie on one straight line from 1 to "
            "5.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.5, 1.5, 12.8, 7.0), (0, 210), (0, 5.5), (0, 25, 50, 75, 100, 150, 200), (0, 1, 2, 3, 4, 5), "time, min", "1/c, with c in mol/L")
    k, _ = fit(2, ALL)
    same(k, 0.0203, 4)
    c.segment(at(0, 1), at(210, 1 + 210 * k), color=TWO, width=1.7)
    readings(c, at, ALL, lambda v: 1 / v)
    words(c, *at(95, 2.3), "the line of second order", pos="right", colour=TWO)
    says(c, 13.2, 0.35, "invented readings")
