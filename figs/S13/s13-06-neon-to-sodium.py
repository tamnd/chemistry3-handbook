"""S13, Chapter 6, fig:tea-neon-to-sodium. The same story one floor up."""

from _s13_06_pair import pair

from chb.figlib import FULL, figure


@figure("s13-06-neon-to-sodium", size=(FULL, 2.8), kind="drawing",
        alt="Left, neon: a nucleus with 10 plus, a ring with 2 and a ring with 8 electrons, first price 21.6 electronvolts. Right, "
            "sodium: a nucleus with 11 plus, the same two rings, and one new electron on a third ring, first price 5.14 "
            "electronvolts. The new electron is farther out, and ten electrons stand between.")
def ne_na(c):
    pair(c, 2.8, "Ne", "Na", 0.7, 0.68, "The new electron is farther out, and 10 electrons stand between.")
