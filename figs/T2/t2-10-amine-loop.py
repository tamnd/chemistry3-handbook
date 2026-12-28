"""T2, Chapter 10, fig:abx-amine-loop. Flow sheet of a wash with a loop of solvent."""

from _t2 import HEAT, MOLECULES, MOMENTUM, flux, page, words
from _t2_10 import PURPLE, heap, left, random, shell, under, wet

from chb.figlib import FULL, figure


@figure("t2-10-amine-loop", size=(FULL, 3.4), kind="apparatus",
        alt="Two towers. In the left one a rich gas goes in below and clean gas leaves above. The full solvent goes from its bottom "
            "to the top of the right tower, where heat comes in, and carbon dioxide leaves above. The empty solvent goes back to "
            "the top of the left tower.")
def views(c):
    page(c, FULL, 3.4)
    rng = random.Random(9)
    for x in (2.9, 8.5):
        shell(c, x, 1.7, x + 1.9, 7.0)
        heap(c, rng, x + 0.05, 2.5, x + 1.85, 5.9, r=0.27, wet=False)
    c.arrow((0.9, 2.1), (2.9, 2.1), color=MOMENTUM, width=1.6)
    words(c, 0.2, 2.75, ["rich gas"], pos="right", colour=MOMENTUM)
    c.path([(3.85, 7.0), (3.85, 7.7), (2.0, 7.7)], color=MOMENTUM, width=1.6, arrow="->")
    words(c, 1.85, 7.7, "clean gas", pos="left", colour=MOMENTUM)
    c.path([(9.45, 7.0), (9.45, 7.7), (11.2, 7.7)], color=MOLECULES, width=1.6, arrow="->")
    words(c, 11.35, 7.7, ["carbon", "dioxide"], pos="right", colour=MOLECULES)
    c.path([(3.85, 1.7), (3.85, 0.9), (6.2, 0.9), (6.2, 6.4), (8.5, 6.4)], color=PURPLE, width=2.4, arrow="->")
    c.segment((5.9, 5.0), (6.5, 5.0), color="#FFFFFF", width=7.0)
    c.path([(9.0, 1.7), (9.0, 0.9), (7.1, 0.9), (7.1, 5.0), (5.5, 5.0), (5.5, 6.4), (4.8, 6.4)], color=PURPLE, width=1.5, arrow="->")
    flux(c, (12.4, 2.3), (10.4, 2.3), "heat", width=1.4)
    words(c, 11.5, 2.9, "heat", colour=HEAT)
    words(c, 5.0, 0.45, "full solvent", colour=PURPLE)
    words(c, 8.2, 0.45, "empty solvent", colour=PURPLE)
    words(c, 2.75, 4.4, ["cool,", "under", "pressure"], pos="left")
    words(c, 10.55, 4.6, ["hot, or", "without", "pressure"], pos="right")
