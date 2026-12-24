"""B1, Chapter 6, fig:hbn-two-models. All chains together (Monod, Wyman and Changeux) and one after another (Koshland)."""

from _b1 import page
from _b1_06 import four, words
from chb.figlib import FULL, figure

H = 3.0
ORDER = (0, 1, 3, 2)                # the way round in which the seats fill


@figure("b1-06-two-models", size=(FULL, H), kind="drawing",
        alt="Above, two rows of five molecules with none to four guests: all four seats square in the upper row, all four round in the lower one. Double arrows between the rows favour the squares on the left and the rounds on the right. Below, one row of five molecules: each guest turns only its own seat from square to round.")
def f(c):
    page(c, FULL, H)
    xs = [3.6 + 2.15 * k for k in range(5)]
    words(c, (0.2, 6.75), "all together", "right", "ink")
    for y, firm, name in ((5.95, False, "T"), (3.9, True, "R")):
        words(c, (2.3, y), name, "center", "ink")
        for k, x in enumerate(xs):
            four(c, x, y, 0.58, ORDER[:k], firm)
            if k:
                c.arrow((xs[k - 1] + 0.7, y), (x - 0.7, y), both=True, color="muted", width=0.8)
    for k, x in enumerate(xs):
        c.arrow((x - 0.1, 5.25), (x - 0.1, 4.6), color="#0F6868", width=0.6 + 0.35 * k)
        c.arrow((x + 0.1, 4.6), (x + 0.1, 5.25), color="#B45309", width=2.0 - 0.35 * k)
    c.segment((0.2, 2.85), (13.2, 2.85), color="light", width=0.8)
    words(c, (0.2, 2.4), "one after another", "right", "ink")
    for k, x in enumerate(xs):
        four(c, x, 1.45, 0.58, ORDER[:k], list(ORDER[:k]))
        if k:
            c.arrow((xs[k - 1] + 0.7, 1.45), (x - 0.7, 1.45), both=True, color="muted", width=0.8)
        words(c, (x, 0.4), f"{k} guest{'' if k == 1 else 's'}", "center")
