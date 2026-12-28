"""Q2, Chapter 9, fig:spr-order. The order of the start and the temperature in the first three picoseconds."""

from _q2_09 import FULL, argon, graph, page, through

from chb.figlib import figure


@figure("q2-09-order-is-lost", size=(FULL, 2.6), kind="graph",
        alt="Two graphs over the first three picoseconds. Left: the order falls from 1 to below 0.2 in two picoseconds. Right: the temperature "
            "falls from 400 to about 200 kelvin in the first half picosecond and then shakes.")
def fig(c):
    page(c, FULL, 2.6)
    q = [r for r in argon("first-run") if r["time_ps"] <= 3]
    f = graph(c, (1.2, 1.5, 6.2, 5.4), (0, 3), (0, 1.05), (0, 1, 2, 3), (0, 0.5, 1), "time / ps", "order")
    through(c, f, [(r["time_ps"], r["order"]) for r in q], width=1.8)
    g = graph(c, (8.2, 1.5, 13.2, 5.4), (0, 3), (0, 420), (0, 1, 2, 3), (0, 100, 200, 300, 400), "time / ps", "temperature / K")
    through(c, g, [(r["time_ps"], r["temperature_K"]) for r in q], width=1.8)
