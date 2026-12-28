"""T3, Chapter 6, fig:nrj-a-day-of-a-grid. Carbon dioxide for one kilowatt hour in the 48 half hours of a day."""

from _t3 import GREY, WATER, page, words
from _t3_06 import day, graph
from chb.figlib import FULL, figure


@figure("t3-06-a-day-of-a-grid", size=(FULL, 3.0), kind="graph",
        alt="A line of steps over the 24 hours of a day. It stays near 75 grams after midnight, falls to 48 at four in the morning,"
            " climbs to 140 at eight, dips to 112 before noon, and reaches 215 at half past seven in the evening. A broken level "
            "line marks the mean, 141.")
def views(c):
    page(c, FULL, 3.0)
    v = day()
    f = graph(c, (1.6, 1.35, 13.0, 6.4), (0, 24), (0, 250), range(0, 25, 4), range(0, 251, 50), "hour of the day", "g of carbon dioxide for 1 kWh")
    xs = [t for i in range(48) for t in (i / 2, i / 2 + 0.5)]
    f.curve((xs, [g for g in v for _ in (0, 1)]), color=WATER, width=1.9)
    f.curve(((0, 24), (141, 141)), color=GREY, width=1.2, dash="dashed")
    x, y = f(0.4, 156)
    words(c, x, y, "mean of the day 141", pos="right", colour=GREY)
    x, y = f(4.25, 25)
    words(c, x, y, "48 at 04:00")
    x, y = f(19.6, 234)
    words(c, x, y, "215 at 19:30")
