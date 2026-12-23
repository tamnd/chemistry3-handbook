"""A2, Chapter 9, fig:exh-tests. From a missing signal to a reason."""

from _a2_09 import FULL, GREY, PROTON, RIGHT, WRONG, figure, page
from _a2_ideas import box, link


@figure("a2-09-summary-tests", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A chart that goes down. Do the account. If it comes out even, two places may share one signal. If hydrogens are missing, ask what is left over. With O or N "
            "left over and heavy water as the solvent, it has swapped. In all other cases look at the edge, the floor, the big lines and the program. Then change one thing: "
            "what comes out was hidden, what stays away is a real absence for this test.")
def tests(c):
    page(c, FULL, 3.6)
    a = box(c, 4.6, 8.55, 4.6, 0.75, "Do the account.", RIGHT, strong=True)
    even = box(c, 11.0, 8.55, 4.4, 1.0, ["one signal for two places:", "look at the area"], PROTON)
    b = box(c, 4.6, 6.8, 6.2, 0.95, ["Is O or N left over,", "and was the solvent heavy water?"], RIGHT, strong=True)
    swap = box(c, 11.0, 6.8, 4.4, 1.0, ["swapped: this sheet", "says nothing about OH"], PROTON)
    d = box(c, 4.6, 4.7, 8.6, 1.35, ["Look at the window, the floor,", "the big lines, the areas of the others,", "and the program."], RIGHT, strong=True)
    e = box(c, 4.6, 2.75, 6.2, 0.75, "Change one thing.", RIGHT, strong=True)
    f = box(c, 2.35, 0.85, 4.3, 1.0, ["it comes out:", "it was hidden"], PROTON)
    g = box(c, 8.9, 0.85, 7.0, 1.0, ["it stays away:", "write this down with your tests"], WRONG)
    link(c, a, even, "even", side=1)
    link(c, a, b, "some are missing", side=1)
    link(c, b, swap, "yes", side=1)
    link(c, b, d, "no", side=1)
    link(c, d, e)
    link(c, e, f)
    link(c, e, g)
    link(c, (11.0, 6.8, 4.4, 1.0), (9.6, 2.75, 3.6, 0.75), "test it", side=1, dash="dashed", colour=GREY)
    box(c, 11.0, 2.75, 4.2, 0.75, "DMSO, or the mass", GREY)
