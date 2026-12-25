"""M1, Chapter 4, fig:stg-monomer-goes-first. The share of single molecules and the mean length against the conversion."""

from _m1_04 import ONE, TWO, dot, graph, length, page, words

from chb.figlib import FULL, figure


@figure("m1-04-monomer-goes-first", size=(FULL, 2.95), kind="graph",
        alt="Two graphs with the same axis, the conversion from 0 to 100 percent. Left: the share of the units that are single molecules falls from 100 percent to 25 percent at half conversion and to "
            "1 percent at 90 percent. Right: the mean length stays near the bottom, is 2 units at half conversion and 10 at 90 percent, and then turns up.")
def first(c):
    page(c, FULL, 2.95)
    f = graph(c, (0, 100), (0, 100), (1.2, 1.25, 6.0, 6.55), range(0, 101, 25), range(0, 101, 25), "conversion, percent", "single molecules, percent of the units")
    f.curve(lambda p: (100 - p) ** 2 / 100, color=TWO, width=1.8)
    g = graph(c, (0, 100), (0, 50), (8.0, 1.25, 12.8, 6.55), range(0, 101, 25), range(0, 51, 10), "conversion, percent", "mean length, units")
    g.curve(lambda p: length(p / 100), 0, 98, color=ONE, width=1.8, n=400)
    for p, single, mean in ((50, 25, 2), (90, 1, 10)):
        assert abs((100 - p) ** 2 / 100 - single) < 1e-9 and abs(length(p / 100) - mean) < 1e-9
        dot(c, f(p, single), colour=TWO, r=0.1)
        dot(c, g(p, mean), colour=ONE, r=0.1)
        words(c, *f(p, single), f"{single}", pos="above right", gap=4)
        words(c, *g(p, mean), f"{mean}", pos="above left", gap=4)
