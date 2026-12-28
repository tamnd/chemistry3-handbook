"""T3, Chapter 1, fig:www-pipe-filter-fence. The same waste at four places, and the heap grows on the way to the right."""

from itertools import pairwise

from _t3 import GONE, GREY, ROUND, arrow, heap, page, ruler, says, words
from chb.figlib import FULL, figure


@figure("t3-01-pipe-filter-fence", size=(FULL, 2.9), kind="drawing",
        alt="Four stations from left to right: the reaction, the pipe, the filter, the fence. The heap over each is larger than the"
            " one before: 100 kg, 100 kg, 250 kg with the used filter, and 3000 kg with the soil. A "
            "violet arrow at the pipe goes back to the reaction.")
def views(c):
    page(c, FULL, 2.9)
    xs, floor = (1.25, 4.0, 6.9, 10.9), 2.0
    names = (["in the", "reaction"], ["in the", "pipe"], ["at the", "filter"], ["at the", "fence"])
    mass = (100, 100, 250, 3000)
    for x, n, m in zip(xs, names, mass, strict=True):
        words(c, x, 0.75, n)
        top = heap(c, x, floor, m, 25, 0.29)[2]
        words(c, x, top + 0.32, f"{m} kg", colour=GONE)
    for a, b in pairwise(xs):
        arrow(c, [(a + 0.75, 1.55), (b - 0.75 - (1.2 if b > 10 else 0), 1.55)], colour=GREY)
    arrow(c, [(4.0, 3.55), (4.0, 4.1), (1.25, 4.1), (1.25, 3.55)], "round")
    words(c, 2.62, 4.4, "some goes back", colour=ROUND)
    words(c, 6.9, 4.45, ["the waste", "and the filter"])
    words(c, 8.8, 6.2, ["the waste and all", "the earth that", "it has touched"])
    ruler(c, 0.4, 6.2, "25 kg", 0.29)
    says(c, 3.75, 5.7, "our round numbers")
