"""E1, Chapter 11, fig:led-swollen-battery. A flat battery and a swollen one from the side, on a table."""

from _e1 import page, solid
from _e1_11 import cross, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-swollen-battery", size=(FULL, 1.5), kind="drawing",
        alt="Two batteries on a table, seen from the side. The left one is flat. The right one is thick in the middle and rocks on the table. Below it stand three "
            "words, each with a red cross: charge, press, prick.")
def swollen(c):
    page(c, FULL, 1.5)
    for x in (3.0, 10.2):
        solid(c, x - 2.7, 1.25, x + 2.7, 1.5)
    x = 3.0
    c.rounded_rect(x - 1.9, 1.5, x + 1.9, 2.0, 0.1, color="ink", width=1.0, fill=tint("#0369A1", 0.6))
    words(c, x, 0.7, "as it should be: flat")
    x = 10.2
    n = 40
    s = [2 * i / n - 1 for i in range(n + 1)]
    top = [(x + 1.9 * t, 2.08 + 0.15 + 0.62 * (1 - t * t)) for t in s]
    low = [(x + 1.9 * t, 1.5 + 0.35 * t * t) for t in reversed(s)]
    c.path(top + low, closed=True, color="ink", width=1.0, fill=tint("#0369A1", 0.6))
    words(c, x, 3.4, "thick: nobody uses it any more")
    for k, w in enumerate(("charge", "press", "prick")):
        cross(c, x - 2.35 + 1.85 * k, 0.7, 0.14, width=1.8)
        words(c, x - 2.1 + 1.85 * k, 0.7, w, pos="right")
