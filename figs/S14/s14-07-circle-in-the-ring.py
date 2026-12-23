"""S14, Chapter 7, fig:rng-circle. Three ways to write benzene."""

from _s14 import page
from _s14_06 import flat
from _s14_07 import SHARED, corners, ring

from chb.figlib import FULL, figure


@figure("s14-07-circle-in-the-ring", size=(FULL, 1.75), kind="structure",
        alt="Three ways to write benzene. Left, with all letters: six C in a ring with three double lines, and one H at each C. Middle, a ring of six with "
            "three double lines and no letters. Right, a ring of six with a circle in it.")
def ways(c):
    page(c, FULL, 1.75)
    inner, outer = corners((0, 0), 1.0), corners((0, 0), 1.85)
    atoms = [("C", *p) for p in inner] + [("H", *p) for p in outer]
    bonds = [(k, (k + 1) % 6, 2 if k % 2 == 0 else 1) for k in range(6)] + [(k, k + 6, 1) for k in range(6)]
    flat(c, (2.4, 2.55), atoms, bonds, bond=0.98, gap=0.2, colour=SHARED)
    ring(c, (7.0, 2.55), 1.15, double="a")
    ring(c, (11.2, 2.55), 1.15, circle=True)
    for x, words in ((2.4, "all letters"), (7.0, "one of two drawings"), (11.2, "one drawing")):
        c.text((x, 0.25), words, size="small")
