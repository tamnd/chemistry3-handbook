"""P1, Chapter 8, fig:pul-pull-table. The main groups in shades of the electronegativity on Pauling's scale."""

from _p1_08_chi import PAULING

from chb.figlib import FULL, figure
from chb.figlib.ptable import ptable

NONE = {"He", "Ne", "Ar", "Rn"}


@figure("p1-08-pull-table", size=(FULL, 2.9), kind="periodic-table",
        alt="The main groups of the periodic table, shaded by the electronegativity on the scale of Pauling. The palest cells, "
            "below 1, are the metals at the lower left. The darkest, above 2.8, are nitrogen, oxygen, fluorine, "
            "chlorine, bromine and krypton. Fluorine has 3.98. Helium, neon, argon and radon have no value.")
def table(c):
    assert sorted(PAULING, key=PAULING.get)[-4:] == ["N", "Cl", "O", "F"] and min(PAULING, key=PAULING.get) == "Cs"
    ptable(c, PAULING, [0.7, 1.0, 1.6, 2.3, 2.8, 4.0], title="electronegativity, scale of Pauling", only={*PAULING, *NONE})
