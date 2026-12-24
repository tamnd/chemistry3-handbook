"""F7, Chapter 4, fig:mtb-classes. The table with lines between the classes."""

from _f7 import page
from _f7_04 import SIX, back, grid, product, soft, then

from chb.figlib import WIDE, figure


@figure("f7-04-classes-of-ammonia", size=(WIDE, 2.6), kind="drawing",
        alt="The table of the six moves of ammonia. Thick lines after the first and after the third move, across and down, cut it into nine blocks. Over the columns stand the names of the classes: E, 2 C 3 and 3 sigma v.")
def classes(c):
    page(c, WIDE, 2.6)
    sets = []
    for r in SIX:
        s = [q for q in SIX if q in {then(then(p, r), back(p)) for p in SIX}]
        if s not in sets:
            sets.append(s)
    assert sets == [["E"], ["C3", "C3^2"], ["s1", "s2", "s3"]]
    x, y, cell = 2.6, 5.75, 0.78
    box = grid(c, x, y, SIX, product(SIX), cell, shade=lambda i, j, n: soft(n))
    right, low = box(5, 5)[0] + cell / 2, box(5, 5)[1] - cell / 2
    at = 0
    for s, name in zip(sets, ("E", "2C_3", r"3\sigma_\mathrm{v}"), strict=True):
        middle = box(0, at)[0] + (len(s) - 1) * cell / 2
        c.label((middle, y + 0.33), name, pos="center")
        c.label((x - 0.45, box(at, 0)[1] - (len(s) - 1) * cell / 2), name, pos="center")
        at += len(s)
        if at < 6:
            p, q = box(0, at)[0] - cell / 2, box(at, 0)[1] + cell / 2
            c.segment((p, y), (p, low), color="ink", width=2.4)
            c.segment((x, q), (right, q), color="ink", width=2.4)
