"""T4, Chapter 7: the voltage and the share of the current of a cell over six years."""

from _t4_07 import dot, ENERGY, graph, page, SALT_INK, says, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-problem-old-cell", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs over the years 0 to 6. Above, the voltage: 3.05, 3.07, 3.10, 3.14, 3.19, 3.25, 3.35 volts. Below, the share of the current that makes the product: 0.965, 0.960, 0.952, 0.943, 0.933, 0.920, 0.910. Open rings, invented.")
def f(c):
    page(c, FULL, H)
    years = tuple(range(7))
    volts = (3.05, 3.07, 3.10, 3.14, 3.19, 3.25, 3.35)
    share = (0.965, 0.960, 0.952, 0.943, 0.933, 0.920, 0.910)
    g = graph(c, (0, 6), (3.0, 3.4), (2.6, 4.4, 11.0, 6.8), years, (3.0, 3.05, 3.1, 3.15, 3.2, 3.25, 3.3, 3.35, 3.4), "", "voltage, V", xl=[""] * 7, yl=("3.0", "", "3.1", "", "3.2", "", "3.3", "", "3.4"))
    f = graph(c, (0, 6), (0.90, 0.98), (2.6, 1.3, 11.0, 3.5), years, (0.90, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98), "years", "share of the current that is used", down=0.75, yl=("0.90", "", "0.92", "", "0.94", "", "0.96", "", "0.98"))
    for h, values, ink in ((g, volts, SALT_INK), (f, share, ENERGY)):
        c.path([h(a, b) for a, b in zip(years, values)], color=ink, width=1.4)
        for a, b in zip(years, values):
            dot(c, *h(a, b), "invented", ink, 2.4)
    says(c, 13.3, 0.35, "invented")
