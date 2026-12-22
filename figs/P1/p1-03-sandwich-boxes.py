"""P1, Chapter 3, fig:lim-sandwich-boxes. Two tables with bread and cheese, before and after."""

from _p1_03 import sandwich, slice_of_bread, slice_of_cheese

from chb.figlib import FULL, figure

COLOURS = "real"

CASES = ((7, 2), (7, 4))                     # slices of bread, slices of cheese
ENDS = [min(b // 2, k) for b, k in CASES]
assert ENDS == [2, 3] and [(b - 2 * n, k - n) for (b, k), n in zip(CASES, ENDS)] == [(3, 0), (1, 1)]

ALT = ("Two tables. (a) Seven slices of bread and two of cheese make two sandwiches, and three slices of bread are "
       "left. (b) Seven slices of bread and four of cheese make three sandwiches, and one slice of each is left.")


@figure("p1-03-sandwich-boxes", size=(FULL, 2.2), panels=2, alt=ALT, kind="drawing")
def sandwich_boxes(*panels):
    for c, (bread, cheese), n in zip(panels, CASES, ENDS):
        c.view(0, 10, -0.2, 7.4)
        for i in range(bread):
            slice_of_bread(c, 0.6 + 1.3 * i, 6.7, 1.15)
        for i in range(cheese):
            slice_of_cheese(c, 0.6 + 1.3 * i, 5.2, 1.15)
        c.arrow((4.5, 4.3), (4.5, 3.3))
        for i in range(n):
            sandwich(c, 0.8 + 1.9 * i, 2.3, 1.45)
        for i in range(bread - 2 * n):
            slice_of_bread(c, 0.6 + 1.3 * i, 0.7, 1.15)
        for i in range(cheese - n):
            slice_of_cheese(c, 0.6 + 1.3 * (bread - 2 * n + i), 0.7, 1.15)
        c.text((9.9, 0.7), "left over", pos="left", gap=0, color="mutedtext")
        c.caption = f"bread {bread}, cheese {cheese}"
