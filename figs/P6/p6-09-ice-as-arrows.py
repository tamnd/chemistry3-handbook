"""P6, Chapter 9, fig:lef-arrows. The same piece of flat ice with atoms and with arrows."""

from _p6_09 import (
    FULL,
    GREY,
    STORE,
    WAY,
    arrow,
    draw_sheet,
    near_atoms,
    page,
    random_sheet,
    water_sheet,
    words,
)
from chb.figlib import figure

COLOURS = "real"


@figure("p6-09-ice-as-arrows", size=(FULL, 2.65), kind="drawing",
        alt="Left nine oxygen atoms on a square net with their hydrogen atoms, two near each oxygen atom. Right the same net with black "
            "points and blue arrows. Each arrow points away from the oxygen atom that has the hydrogen atom near. Two arrows go out at "
            "each point and two come in.")
def f(c):
    page(c, FULL, 2.65)
    right, down = random_sheet(3, 3, 11)
    a, y = 1.45, 4.35
    water_sheet(c, 1.75, y, near_atoms(right, down), 3, 3, a, big=0.23, small=0.13, reach=0.66)
    draw_sheet(c, 8.8, y, right, down, a, stub=0.66, color=WAY, width=1.4, pale=False)
    arrow(c, (6.05, y - a), (7.3, y - a), color=STORE, width=1.6)
    words(c, 3.2, 6.1, "atoms", color=STORE)
    words(c, 10.25, 6.1, "arrows", color=STORE)
    words(c, 6.7, y - a + 0.5, "the same", color=GREY)
