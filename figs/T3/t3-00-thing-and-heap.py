"""T3, Preface, fig:t3-thing-and-heap. One kilogram of a medicine and the heap beside it, on the two roads of the milestone."""

from _t3 import GONE, GREY, MASS, block, page, ruler, says, square, words
from _t3_00 import NEW, OLD

from chb.figlib import figure

ONE, A = 0.1, 0.27


def mixed(c, x, y, waste, solvent, cols):
    """The heap as full rows from the floor at (x, y): first the solvent, grey, then the reagents, hatched ochre. Gives the top."""
    marks = [(1.0, GREY, False)] * round(solvent / ONE)
    n = waste / ONE
    marks += [(1.0, GONE, True)] * int(n) + [(n - int(n), GONE, True)]
    k, row = 0, 0
    while k < len(marks):
        for i in range(cols - row):
            if k < len(marks):
                part, ink, hatch = marks[k]
                square(c, x + (row / 2 + i) * A, y + row * A, A, ink, part, hatch)
                k += 1
        row += 1
    c.segment((x - 0.15, y), (x + cols * A + 0.15, y), color=GREY, width=0.8)
    return y + row * A


@figure("t3-00-thing-and-heap", size=(5.3, 3.3), kind="drawing",
        alt="Two rows, each with one kilogram of a medicine as ten plain squares and a heap beside it at the same scale. On the older road the heap has 6.0 kilograms of lost solvent in grey and 3.7 kilograms of other waste, hatched, together 9.7 kilograms. On the road of 1992 it has 2.4 and 0.77 kilograms, together 3.2 kilograms.")
def heaps(c):
    page(c, 5.3, 3.3)
    words(c, 3.6, 8.0, "the medicine", colour=MASS)
    words(c, 7.2, 8.0, "the heap beside it", colour=GONE)
    for name, floor, (waste, solvent), cols in ((["the older", "road"], 4.6, OLD, 15), (["the road", "of 1992"], 1.35, NEW, 9)):
        words(c, 0.2, floor + 0.5, name, pos="right")
        right, top = block(c, 3.6 - 2.5 * A, floor, 1.0, ONE, A, 5)
        c.segment((3.6 - 2.5 * A - 0.15, floor), (right + 0.15, floor), color=GREY, width=0.8)
        words(c, 3.6, floor - 0.32, "1 kg", colour=MASS)
        x = 7.2 - cols * A / 2
        mixed(c, x, floor, waste, solvent, cols)
        words(c, 7.2, floor - 0.32, f"{waste + solvent:.1f} kg")
        words(c, 9.7, floor + 1.15, f"{waste:.1f} kg did not", pos="right", colour=GONE)
        words(c, 9.7, floor + 0.75, "become product", pos="right", colour=GONE)
        words(c, 9.7, floor + 0.2, f"{solvent:.1f} kg solvent lost", pos="right", colour=GREY)
    ruler(c, 0.2, 0.2, "0.1 kg", A)
    says(c, 13.2, 0.33, "our round numbers")
