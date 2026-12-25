"""P7, Chapter 9, fig:way-check-which-way. Five situations with an empty column, for question 1. The answers are in solutions.md."""

from _p7 import page
from _p7_09 import grid

from chb.figlib import FULL, figure


@figure("p7-09-check-which-way", size=(FULL, 2.5), kind="drawing",
        alt="A table with five rows and an empty last column named way. 1: a partner without charge, liquid at rest. 2: silver ions, thin silver nitrate, no other salt, at rest. 3: the "
            "same with 0.1 moles per litre of potassium nitrate. 4: a partner without charge, stirred, 1 centimetre from the metal. 5: the same glass, 1 micrometre from the metal.")
def which(c):
    page(c, FULL, 2.5)
    grid(c, 0.25, 6.05, (0.8, 3.2, 6.0, 2.95), [
        ["", "partner", "where and how", "way"],
        ["1", "without charge", "liquid at rest", ""],
        ["2", "silver ions", "at rest, no other salt", ""],
        ["3", "silver ions", r"at rest, 0.1 mol/L $\mathrm{KNO_3}$", ""],
        ["4", "without charge", "stirred, 1 cm from the metal", ""],
        ["5", "without charge", "stirred, 1 µm from the metal", ""],
    ], h=0.93, left=3)
