"""E3, Chapter 11, fig:hur-heat-takes. The death of a spore and the loss of vitamin C against the temperature. Computed."""

from _e3_11 import COMPUTED, FULL, SUGAR, arrhenius, dot, figure, graph, lines, math, page


@figure("e3-11-what-the-heat-takes-too", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="How much faster than at 120 degrees, on a scale with powers of ten, from 110 to 140 degrees. A steep line for the death of a "
            "spore goes from 0.1 to 100. A flat line for the loss of vitamin C goes from 0.7 to 2.0. Both are 1 at 120 degrees.")
def heat_takes(c):
    page(c, FULL, 2.7)
    f = graph(c, (110, 140), (-1, 2), (1.3, 1.3, 9.4, 5.9), [110, 120, 130, 140], [-1, 0, 1, 2], "temperature in °C", "times faster than at 120 °C", yl=["0.1", "1", "10", "100"])
    ts = [110 + k for k in range(31)]
    f.trace(ts, [(t - 120) / 10 for t in ts], COMPUTED, 2.0)
    f.trace(ts, [math.log10(arrhenius(48, t, 120)) for t in ts], SUGAR, 2.0)
    dot(c, f.P((120, 0)))
    lines(c, 9.75, 5.6, ["spores die,", "100 times faster"], pos="right", color=COMPUTED)
    lines(c, 9.75, f.P((140, 0.33))[1], ["vitamin C is lost,", "2.0 times faster"], pos="right", color=SUGAR)
