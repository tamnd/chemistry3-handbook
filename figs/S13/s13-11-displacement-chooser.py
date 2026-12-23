"""S13, Chapter 11, fig:fam-displacement-chooser. One of the nine glasses, with its particles: chlorine and an iodide."""

from _s13 import page
from _s13_11 import WATER, ball, cup, free_after, pair

from chb.figlib import FULL, figure

assert free_after("Cl", "I") == "I"


@figure("s13-11-displacement-chooser", size=(FULL, 2.3), kind="drawing",
        alt="Chlorine water, almost colourless, and a colourless solution of sodium iodide give a brown glass. Under the glasses stand the particles: one pair of chlorine atoms and two iodide ions become two "
            "chloride ions and one pair of iodine atoms.")
def one(c):
    page(c, FULL, 2.3)
    for x, colour, words in ((1.9, WATER["Cl"], "chlorine water"), (6.0, WATER[None], "sodium iodide"), (11.2, WATER["I"], "afterwards")):
        cup(c, x, 2.7, 2.0, 2.1, 0.7, colour)
        c.text((x, 5.3), words, pos="center")
    c.text((3.95, 3.6), "+", pos="center", size="large")
    c.arrow((7.7, 3.6), (9.4, 3.6), color="ink", width=1.4)
    pair(c, 1.9, 1.4, "Cl", 0.42)
    for d in (-0.5, 0.5):
        ball(c, 6.0 + d, 1.4, "I", 0.42, charge="-")
        ball(c, 10.1 + d, 1.4, "Cl", 0.42, charge="-", size="tiny")
    c.arrow((7.7, 1.4), (9.1, 1.4), color="ink", width=1.4)
    pair(c, 12.2, 1.4, "I", 0.42)
    c.text((7.0, 0.45), "The sodium ions are not drawn, because nothing happens to them.", pos="center", size="footnotesize", color="mutedtext")
