"""S15, Chapter 11, fig:bur-hidden-bread. A closed box of bread is counted with slices of cheese."""

from _s15 import GREY, page
from _s15_11 import MARK, cheese, over, words

from chb.figlib import FULL, figure, tint


def bow(a, b, d, e):
    """A smooth curve from a to e that b and d pull to their side."""
    return [tuple((1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * q + 3 * (1 - t) * t * t * u + t ** 3 * v for p, q, u, v in zip(a, b, d, e, strict=True)) for t in [k / 40 for k in range(41)]]


@figure("s15-11-hidden-bread", size=(FULL, 2.2), kind="drawing",
        alt="In the middle stands a closed box with a slot in its top and the words how many slices of bread. On the left twelve slices of cheese lie in three rows of four, and an arrow goes from them into the slot. On the right lies one slice of cheese in a dashed frame, and an arrow comes to it out of the slot.")
def f(c):
    page(c, FULL, 2.2)
    for i in range(12):
        cheese(c, 0.7 + 0.82 * (i % 4), 3.55 - 0.82 * (i // 4), 0.8)
    words(c, 1.93, 0.95, ["12 slices of cheese", "stay in the box"])
    c.path([(4.7, 0.5), (8.9, 0.5), (8.9, 3.4), (4.7, 3.4)], closed=True, width=1.3, fill=tint(GREY, 0.75))
    c.path([(5.9, 3.4), (7.7, 3.4), (7.7, 3.52), (5.9, 3.52)], closed=True, width=0.9, fill="ink")
    words(c, 6.8, 2.4, ["bread, but", "how many slices?"])
    c.path(bow((3.75, 3.6), (4.6, 5.3), (6.4, 5.2), (6.5, 3.75)), color=MARK, width=1.3, arrow="->")
    c.path(bow((7.1, 3.75), (7.2, 5.2), (10.3, 5.3), (10.95, 3.6)), color=MARK, width=1.3, arrow="->")
    cheese(c, 11.1, 2.75, 1.0)
    over(c, 11.1, 2.75, 1.4, 1.4)
    words(c, 11.3, 0.95, ["the 13th slice", "comes back"])
