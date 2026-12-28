"""T6, Chapter 5, fig:hys-push-to-the-right. Which way the tank goes from each temperature, for a feed of 300 K."""

from _t6 import GREY, MADE, REMOVED, page, says, words
from _t6_05 import COLD, HOT, RIDGE, ess, heats, hoop, line

from chb.figlib import FULL, figure


@figure("t6-05-push-to-the-right", size=(FULL, 3.3), kind="graph",
        alt="The red S and the blue wavy line with three rings at 301, 343 and 419 kelvins. In a strip above the graph arrows point "
            "to the right where more heat is made, between 343 and 419 and below 301, and to the left where more is removed, "
            "between 301 and 343 and above 419. So the arrows point to the outer rings and away from the middle one.")
def views(c):
    page(c, FULL, 3.3)
    at = heats(c, (1.5, 1.4, 9.6, 6.0), ylabel="")
    words(c, 2.25, 6.45, "heat, in K", pos="right", colour="mutedtext")
    ess(c, at, 290, 440)
    line(c, at, 300, high=127)
    Y = 7.15
    for t in (COLD, RIDGE, HOT):
        hoop(c, at(t, t - 300))
        p = at(t, t - 300)
        c.segment((p[0], p[1] + 0.16), (p[0], Y + 0.32), color=GREY, width=0.8, dash="dotted")
        words(c, p[0], Y + 0.62, f"{t:.0f}")
    x = [at(t, 0)[0] for t in (290, COLD, RIDGE, HOT, 440)]
    for a, b, n, ink in ((x[1], x[2], 3, REMOVED), (x[2], x[3], 5, MADE), (x[3], x[4], 1, REMOVED), (x[0], x[1], 1, MADE)):
        for k in range(n):
            u, v = a + (b - a) * (k + 0.18) / n, a + (b - a) * (k + 0.82) / n
            c.arrow(*(((u, Y), (v, Y)) if ink == MADE else ((v, Y), (u, Y))), color=ink, width=2.2)
    words(c, 9.9, Y, "where the tank goes", pos="right")
    words(c, 9.9, 5.0, ["red is higher:", "it gets warmer"], pos="right", colour=MADE)
    words(c, 9.9, 3.6, ["blue is higher:", "it gets colder"], pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
