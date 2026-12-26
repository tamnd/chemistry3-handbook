"""M1, Chapter 4, fig:stg-length-against-conversion. The mean length from the Carothers equation, with four marks."""

from _m1_04 import ONE, dot, graph, length, page, words

from chb.figlib import FULL, figure


@figure("m1-04-length-against-conversion", size=(FULL, 3.0), kind="graph",
        alt="The mean number of units in a chain, from 0 to 120, against the conversion from 0 to 100 percent. The curve stays near the bottom until about 80 percent and then turns up like a wall. "
            "Four marks: 10 units at 90 percent, 20 at 95, 50 at 98 and 100 at 99 percent.")
def wall(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 100), (0, 120), (1.2, 1.25, 12.6, 6.75), range(0, 101, 10), range(0, 121, 20), "conversion, percent of the ends", "mean length, units")
    f.curve(lambda p: length(p / 100), 0, 100 * (1 - 1 / 120), width=1.8, n=500)
    for p, up in ((90, 0), (95, 15), (98, 0), (99, 0)):
        x = length(p / 100)
        assert round(x, 6) in (10, 20, 50, 100)
        dot(c, f(p, x), colour=ONE, r=0.1)
        if up:
            c.segment(f(p, x), f(p - 4, x + up), color="muted", width=0.6)
        words(c, *(f(p - 4.5, x + up) if up else f(p - 1.2, x + (3 if p == 90 else 0))), rf"{x:.0f} units at {p} \%", pos="left", gap=2)
