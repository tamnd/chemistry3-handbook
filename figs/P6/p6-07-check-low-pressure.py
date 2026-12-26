"""P6, Chapter 7, fig:keq-check-low. The same iodine at two pressures; the second picture is to be filled in."""

from _p6_07 import ENERGY, FULL, GREY, SMALL, elements, page, places, rect, split, two_atoms, words

from chb.figlib import figure

assert round(72 * split(1000, 1)) == 2


@figure("p6-07-check-low-pressure", size=(FULL, 2.5), kind="drawing",
        alt="Left: a short cylinder with a piston at 1 bar and 1000 kelvin, with 35 molecules of iodine and 2 single atoms. Right: a long cylinder "
            "with the piston far out at 0.01 bar and 1000 kelvin. It is empty, with a question mark.")
def f(c):
    page(c, FULL, 2.5)
    for x, long, p in ((0.6, 3.2, "1 bar"), (5.3, 7.4, "0.01 bar")):
        c.path([(x + long + 0.35, 5.2), (x, 5.2), (x, 1.3), (x + long + 0.35, 1.3)], width=1.6)
        rect(c, x + long - 0.25, 1.36, x + long, 5.14, color="ink", fill=GREY, k=0.5, width=0.9)
        words(c, x + long / 2, 5.75, f"{p}, 1000 K", color=ENERGY)
    spots = places(5, 37, 0.95, 1.65, 3.2, 4.85, 0.4)
    for i, q in enumerate(spots):
        if i < 35:
            two_atoms(c, *q, "I", "I", turn=61 * i, r=0.11, show="none")
        else:
            elements.atom(c, q, "I", r=0.12, show="none")
    words(c, 2.1, 0.75, "35 molecules, 2 atoms", size=SMALL)
    words(c, 9.0, 3.25, "?", color=GREY)
    words(c, 9.0, 0.75, "the same iodine; the room is drawn too small", size=SMALL, color=GREY)
