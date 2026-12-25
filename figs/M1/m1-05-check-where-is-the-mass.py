"""M1, Chapter 5, fig:flr-check-where-is-the-mass. The share of the mass in three samples."""

from _m1_05 import CASES, graph, page, share, words

from chb.figlib import FULL, figure


@figure("m1-05-check-where-is-the-mass", size=(FULL, 2.7), kind="graph",
        alt="The share of the mass in percent against the length from 0 to 300 units for three samples. U has its top of 1.9 percent at 20 units, V one of 0.9 percent at 40 units and W one of 0.4 percent at 100 units.")
def where(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 300), (0, 2), (1.2, 1.25, 12.6, 5.95), range(0, 301, 20), [0, 0.5, 1, 1.5, 2], "length, units", "share of the mass, percent")
    for name, p, x, y, (_, colour, dash) in (("U", 0.95, 32, 1.8, CASES[0]), ("V", 0.975, 58, 0.98, CASES[1]), ("W", 0.99, 112, 0.5, CASES[2])):
        c.path([f(k, 100 * share(p, k)) for k in range(1, 301)], color=colour, width=1.8, dash=dash)
        words(c, *f(x, y), name, colour=colour)
