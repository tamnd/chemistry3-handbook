"""T1, Chapter 4, Section 3. fig:rxb-three-questions. Conversion, selectivity and yield as parts of one bar."""

from _t1 import GREY, page, words
from _t1_04 import GREEN, block

from chb.figlib import FULL, figure

H = 3.0
X, S = 0.40, 0.90
assert round(X * S, 2) == 0.36
BAD = "#8F5B00"


@figure("t1-04-three-questions", size=(FULL, H), kind="drawing",
        alt="Three bars of the same length below each other, each the whole feed. In the first a part on the left is dark: what reacted, divided by the whole. In the second only the part that reacted has a frame, and most of it is green: what became the product, divided by what reacted. In the third the same green part is divided by the whole.")
def way(c):
    page(c, FULL, H)
    x0, w, h = 0.4, 7.4, 0.8
    rows = ((5.75, "How much reacted?", "conversion"), (3.45, "How much of *that* is product?", "selectivity"),
            (1.15, "How much of the *whole* is product?", "yield"))
    for k, (y, ask, name) in enumerate(rows):
        words(c, x0, y + 1.2, ask.replace("*that*", r"\emph{that}").replace("*whole*", r"\emph{whole}"), pos="right")
        words(c, 8.35, y + h / 2, name, pos="right")
        block(c, x0, y, x0 + w, y + h, GREY, 0.93, 0.6)
        if k == 0:
            block(c, x0, y, x0 + X * w, y + h, GREY, 0.35, 0.8)
        else:
            block(c, x0, y, x0 + X * S * w, y + h, GREEN, 0.5, 0.8)
            block(c, x0 + X * S * w, y, x0 + X * w, y + h, BAD, 0.6, 0.8)
        end = X * w if k == 1 else w
        c.path([(x0, y), (x0 + end, y), (x0 + end, y + h), (x0, y + h)], closed=True, width=1.8)
    for (y, _, _), top, low, wt, wl, ct, cl in zip(rows, ("reacted", "product", "product"), ("whole", "reacted", "whole"),
                                                   (X, X * S, X * S), (1, X, 1), (GREY, GREEN, GREEN), (GREY,) * 3):
        words(c, 12.0, y + 0.72, top)
        c.segment((11.1, y + 0.4), (12.9, y + 0.4), width=1.0)
        words(c, 12.0, y + 0.06, low)
