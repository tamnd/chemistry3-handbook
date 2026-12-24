"""F7, Chapter 4, fig:mtb-error-class. The products of the three mirrors of ammonia."""

from _f7 import page
from _f7_01 import cross
from _f7_04 import grid, product, soft

from chb.figlib import WIDE, figure

MIRRORS = ("s1", "s2", "s3")


@figure("f7-04-error-class-is-a-subgroup", size=(WIDE, 1.6), kind="drawing",
        alt="A table with the three mirrors as rows and as columns. On the diagonal stands E three times. In the other six boxes stand turns: C 3 three times and C 3 squared three times. No box holds a mirror. A red cross stands beside the words: no mirror in nine boxes.")
def nine(c):
    page(c, WIDE, 1.6)
    entries = product(MIRRORS)
    inside = [n for r in entries for n in r]
    assert not any(n in MIRRORS for n in inside) and inside.count("E") == 3
    grid(c, 2.0, 3.8, MIRRORS, entries, 0.86, shade=lambda i, j, n: soft(n))
    cross(c, (6.55, 1.85), 0.2)
    c.text((6.95, 1.85), "no mirror", pos="right", gap=0, tick=True)
