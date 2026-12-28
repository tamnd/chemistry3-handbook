"""B3, Chapter 10, fig:swi-move-the-energy. The shares of the three states against the energy of the right place, for ten repressors and a polymerase of weight 0.05. The moving figure is interactive/move-the-energy."""

from _b3 import page
from _b3_01 import plot, words
from _b3_10 import BRAKE, GREY, WORKER, dot, weight
from chb.figlib import FULL, figure


def shares(e, n=10, p=0.05):
    r = weight(n, e)
    return 1 / (1 + p + r), p / (1 + p + r), r / (1 + p + r)


@figure("b3-10-move-the-energy", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three curves against the energy from 5 to 20 RT. The share of the empty state falls from 95 percent to zero, that of the repressor rises from zero to nearly 100 percent, and both are equal near 13 RT. The share of the polymerase is small and falls too.")
def move_energy(c):
    page(c, FULL, 2.9)
    at = plot(c, 1.4, 1.25, 11.4, 5.3, (5, 20), (0, 1), [5, 8, 10, 13, 15, 18, 20], [0, 0.25, 0.5, 0.75, 1], "how much better the right place is, in $RT$", "share of the time")
    for k, ink in ((0, GREY), (1, WORKER), (2, BRAKE)):
        c.path([at(5 + 0.1 * j, shares(5 + 0.1 * j)[k]) for j in range(151)], color=ink, width=2.0)
    for e in (8, 13, 18):
        dot(c, at(e, shares(e)[2]), BRAKE, 0.1)
    for u, v, t, ink in ((6.6, 0.86, "empty", GREY), (7.3, 0.13, "polymerase", WORKER), (16.6, 0.86, "repressor", BRAKE)):
        words(c, *at(u, v), t, colour=ink)
