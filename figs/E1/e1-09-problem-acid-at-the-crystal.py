"""E1, Chapter 9, fig:scl-problem-crystal. Problem: four hydrogen ions at the edge of the crust, and an empty place for the next moment."""

from _e1 import page, water
from _e1_09 import crystal, proton

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ch.equation({"CaCO3": 2, "H^+": 4}, {"Ca^2+": 2, "CO2": 2, "H2O": 2})


@figure("e1-09-problem-acid-at-the-crystal", size=(WIDE, 2.1), kind="particles",
        alt="Left: the edge of a crystal, three rows of calcium and carbonate ions, four calcium and four carbonate ions in the two lower rows and "
            "one more pair on top, with four hydrogen ions in the water above. Right: the same water, empty, for your drawing.")
def edge(c):
    page(c, WIDE, 2.1)
    for x, words in ((0.1, "before"), (5.6, "after: your drawing")):
        water(c, x, 0.1, x + 5.0, 4.4)
        c.text((x + 2.5, 4.9), words)
    crystal(c, 1.45, 0.6, 4, 3, out=((0, 2), (3, 2)))
    for p in ((0.7, 3.2), (1.75, 3.65), (3.0, 3.75), (4.3, 3.1)):
        proton(c, p)
