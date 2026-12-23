"""S15, Chapter 8, fig:yld-school-precipitate. What a class sees when chalk forms, in four stages."""

from _s15 import GREY, MARK, STRUT, page
from _s15_08 import funnel, glass, heap

from chb.figlib import FULL, figure, tint


@figure("s15-08-school-precipitate", size=(FULL, 1.95), kind="drawing",
        alt="Four stages with arrows. Two glasses with clear liquids. One glass with a white cloudy liquid. A funnel with a filter paper, white powder on the paper and clear liquid in the glass under it. A dry white heap on a filter paper.")
def f(c):
    page(c, FULL, 1.95)
    for x in (0.95, 2.45):
        glass(c, x, 1.0, 1.15, 1.7, 0.5)
    glass(c, 5.2, 1.0, 1.7, 2.0, 0.75, GREY, 0.8)
    for x, y in ((4.7, 1.3), (5.3, 1.6), (5.6, 1.2), (4.9, 1.95), (5.5, 2.2), (5.1, 1.2), (4.65, 2.25)):
        c.circle((x, y), 0.09, n=12, width=0.4, color="muted", fill="white")
    glass(c, 8.6, 1.0, 1.8, 1.7, 0.45)
    funnel(c, 8.6, 2.75, 2.2, powder=0.5)
    c.path([(10.9, 1.15), (13.1, 1.15), (12.85, 1.0), (11.15, 1.0)], closed=True, width=0.9, fill=tint("#A16207", 0.8))
    heap(c, 12.0, 1.15, 1.7, 0.75, k=0.95)
    for a, b in ((3.25, 4.1), (6.3, 7.3), (9.75, 10.6)):
        c.arrow((a, 1.8), (b, 1.8), color=MARK, width=1.5)
    for x, t, u in ((1.7, "two clear", "liquids"), (5.2, "white at once", ""), (8.6, "powder on", "the paper"), (12.0, "dry", "")):
        c.text((x, 0.62), STRUT + t)
        if u:
            c.text((x, 0.22), STRUT + u)
