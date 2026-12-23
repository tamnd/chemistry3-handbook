"""S14, Chapter 6, fig:shp-check-count-groups. Four Lewis structures with a ring at the atom to count at."""

from _s14 import page
from _s14_06 import flat, ringed

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s14-06-check-count-groups", size=(FULL, 1.45), kind="structure",
        alt="Four Lewis structures, A to D, each with a ring round one atom. A, ammonia: the N, with three single bonds and one lone "
            "pair. B, hydrogen cyanide: the C, with a single and a triple bond. C, methanal: the C, with a double and two single bonds. "
            "D, hydrogen peroxide: the left O, with two single bonds and two lone pairs.")
def check(c):
    page(c, FULL, 1.45)
    y, b = 1.75, 1.05
    ringed(c, (1.6, y), 0.5)
    flat(c, (1.6, y), [("N", 0, 0), ("H", -1, 0), ("H", 1, 0), ("H", 0, -1)], [(0, k, 1) for k in (1, 2, 3)], [(0, 90)], bond=b, gap=0.25)
    ringed(c, (5.0, y), 0.36)
    flat(c, (5.0, y), [("C", 0, 0), ("N", 1, 0), ("H", -1, 0)], [(0, 1, 3), (0, 2, 1)], [(1, 0)], bond=b)
    ringed(c, (8.2, y), 0.36)
    flat(c, (8.2, y), [("C", 0, 0), ("O", 0, 1), ("H", -0.87, -0.5), ("H", 0.87, -0.5)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)],
         [(1, 30), (1, 150)], bond=b)
    ringed(c, (11.05, y), 0.5)
    flat(c, (11.05, y), [("O", 0, 0), ("O", 1.05, 0), ("H", -1, 0), ("H", 2.05, 0)], [(0, 1, 1), (0, 2, 1), (1, 3, 1)],
         [(0, 90), (0, -90), (1, 90), (1, -90)], bond=0.98)
    for u, t in zip((0.35, 3.65, 6.85, 9.75), "ABCD", strict=True):
        c.text((u, 3.35), rf"\textbf{{{t}}}")
