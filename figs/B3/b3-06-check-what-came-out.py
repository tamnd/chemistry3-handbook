"""B3, Chapter 6, fig:trx-check-out. Three glasses after a reaction, a: two helices of DNA, b: the helix and a message, c: only a message. Check question."""

from _b3 import page
from _b3_01 import glass, helix, words
from chb.figlib import FULL, figure


@figure("b3-06-check-what-came-out", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four glasses. Before: one double helix. After, glass a: two double helices. Glass b: one double helix and one purple single thread. Glass c: only a purple single thread, and no double helix.")
def check_out(c):
    page(c, FULL, 1.75)
    for x, t in ((1.8, "before"), (5.3, "a"), (8.6, "b"), (11.9, "c")):
        glass(c, x, 0.75, 2.7, 3.3, 0.78)
        words(c, x, 0.35, t)
    helix(c, 0.75, 2.2, 2.1)
    helix(c, 4.25, 2.6, 2.1)
    helix(c, 4.25, 1.6, 2.1)
    helix(c, 7.55, 2.6, 2.1)
    helix(c, 7.55, 1.6, 2.1, one=True)
    helix(c, 10.85, 2.1, 2.1, one=True)
    c.arrow((3.35, 2.3), (3.8, 2.3), color="ink", width=1.4)
