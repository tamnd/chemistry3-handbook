"""P7, Chapter 14, fig:abs-check-sign-of-a-step. Five steps, for a question."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, figure

STEPS = (r"$\frac12\,\mathrm{H_2}$ gas becomes atoms H", r"an atom H becomes $\mathrm{H^+}$ and a waiting electron", r"$\mathrm{H^+}$ goes from outside into the water",
         "a waiting electron falls into the platinum", "an electron that sits in the water goes to rest outside")


@figure("p7-14-check-sign-of-a-step", size=(4.77, 1.95), kind="map",
        alt="A table with five steps and an empty column for the sign: gas becomes atoms, an atom becomes a proton and a waiting electron, a proton goes into the water, a waiting electron falls into the platinum, an electron in the water goes to rest outside.")
def signs(c):
    page(c, 4.77, 1.95)
    words(c, (0.3, 9.9), ("Step", "Sign, + or −"), tuple((s, "") for s in STEPS), 4.55, 0.74, 11.9)
