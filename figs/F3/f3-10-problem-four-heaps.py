"""F3, Chapter 10, fig:odd-problem-four-heaps. Four heaps of nine readings with one mean and different medians or MADs."""

from _f3_10 import FAR, READ, mad, mean, median, piles

from chb.figlib import FULL, figure

HEAPS = {"a": (3, 3, 4, 4, 4, 5, 5, 7, 10), "b": (1, 1, 2, 2, 5, 8, 8, 9, 9), "c": (0, 3, 5, 5, 6, 6, 6, 7, 7), "d": (3, 4, 4, 5, 5, 5, 6, 6, 7)}


@figure("f3-10-problem-four-heaps", size=(FULL, 2.3), kind="graph",
        alt="Four dot heaps on lines from 0 to 10, each with nine dots and a triangle at 5 for the mean. (a) 3, 3, 4, 4, 4, 5, 5, 7 and 10. "
            "(b) 1, 1, 2, 2, 5, 8, 8, 9 and 9. (c) 0, 3, 5, 5, 6, 6, 6, 7 and 7. (d) 3, 4, 4, 5, 5, 5, 6, 6 and 7.")
def four_heaps(c):
    assert [(mean(h), median(h), mad(h)) for h in HEAPS.values()] == [(5, 4, 1), (5, 5, 3), (5, 6, 1), (5, 5, 1)]
    for k, (name, heap) in enumerate(HEAPS.items()):
        x0, y = k % 2 * 6.6, -(k // 2) * 2.7
        c.segment((x0, y), (x0 + 5.6, y), width=0.6)
        for v, h in piles(heap):
            c.point((x0 + 0.3 + 0.5 * v, y + 0.2 + 0.36 * h), color=READ, r=3.2)
        for t in (0, 5, 10):
            c.tick((x0 + 0.3 + 0.5 * t, y))
            c.label((x0 + 0.3 + 0.5 * t, y), str(t), pos="below", size="footnotesize", tick=True, gap=11)
        m = x0 + 0.3 + 0.5 * 5
        c.polygon([(m, y), (m - 0.14, y - 0.27), (m + 0.14, y - 0.27)], fill=FAR, color=FAR, width=0.4)
        c.text((x0 - 0.05, y + 1.1), f"({name})", pos="right", gap=0)
