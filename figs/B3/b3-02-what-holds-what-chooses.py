"""B3, Chapter 2, fig:dhm-holds-and-chooses. The faces of the plates hold, and the edges in a plate choose."""

from _b3 import DNA, RIGHT, WRONG, cross, hook, page
from _b3_01 import panel, words
from _b3_02 import TWIST, WET, fitted, plates, seen
from chb.figlib import FULL, figure


@figure("b3-02-what-holds-what-chooses", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left, two thick plates lie on each other, and arrows at the faces between them bear the word hold. Right, two letters whose teeth fit, A with T, have a green mark, and two whose teeth do not fit, A with C, have a red cross. The word here is choose.")
def holds_and_chooses(c):
    page(c, FULL, 2.8)
    panel(c, 0.1, 0.15, 6.6, 6.95, DNA, 0.97)
    panel(c, 6.8, 0.15, 13.35, 6.95, WET, 0.97)
    words(c, 3.35, 6.5, r"\textbf{the faces hold}", colour=DNA)
    words(c, 10.07, 6.5, r"\textbf{the edges choose}", colour=WET)
    for y, turn in ((2.6, 20), (4.95, 20 - TWIST)):
        plates(c, seen((3.35, y), 0.36, turn, 18), 1, chain=False)
    for x in (0.75, 5.95):
        c.arrow((x, 5.0), (x, 4.05), color="#C2410C", width=2.0)
        c.arrow((x, 2.5), (x, 3.45), color="#C2410C", width=2.0)
    words(c, 3.35, 1.25, "between the plates")
    words(c, 3.35, 0.7, "here the helix gains", colour="mutedtext")
    for x, b, ok in ((8.6, "T", True), (11.3, "C", False)):
        fitted(c, x, 2.1, "A", b)
        (hook if ok else cross)(c, x + 1.0, 3.35, 0.22)
        words(c, x, 5.1, "fits" if ok else "does not fit", colour=RIGHT if ok else WRONG)
    words(c, 10.07, 1.25, "in the plate")
    words(c, 10.07, 0.7, "here a wrong partner pays", colour="mutedtext")

