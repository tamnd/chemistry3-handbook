"""S14, Chapter 9, fig:gec-problem-pairs. Four pairs of molecules with their electrons and their ends."""

from _s14 import page
from _s14_09 import four_pairs

from chb.figlib import FULL, figure


@figure("s14-09-problem-who-boils-first", size=(FULL, 3.6), kind="molecule-3d",
        alt="Four frames with two molecules each. (a) Methane, 10 electrons, and tetrachloromethane, 74, both without ends. (b) Hexane, a chain, and 2,2-dimethylbutane, "
            "branched, 50 electrons each, without ends. (c) Propane, 26 electrons, no ends, and chloromethane, 26 electrons, 1.87 D. (d) HCl, 18 electrons, 1.08 D, and "
            "chlorine, 34 electrons, no ends.")
def problem(c):
    page(c, FULL, 3.6)
    four_pairs(c, lambda two: ([(f"{m[3]} electrons", "no ends" if m[4] < 0.1 else f"{m[4]:.2f} D") for m in two], None))
