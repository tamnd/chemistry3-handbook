"""S15, Chapter 6, fig:lou-six-to-a-mole. The same line for a few molecules, for dozens and for moles."""

from _s15 import page, table
from _s15_06 import eq, group

from chb.figlib import FULL, figure

eq("24 H2 + 12 O2 -> 24 H2O")


def few(species, n):
    return lambda c, x, y: group(c, x, y, species, n, 0.2, cols=2)


@figure("s15-06-six-to-a-mole", size=(FULL, 1.6), kind="drawing",
        alt="A table for the reaction 2 H2 plus O2 to 2 H2O. A few: 2 molecules, 1 molecule, 2 molecules, drawn as balls. Dozens: 2 dozen, 1 dozen, 2 dozen. Moles: 2 mol, 1 mol, 2 mol.")
def f(c):
    page(c, FULL, 1.6)
    table(c, 0.2, 3.9, (2.6, 3.4, 3.4, 3.7), [["a few", few("H2", 2), few("O2", 1), few("H2O", 2)], ["dozens", "2 dozen", "1 dozen", "2 dozen"], ["moles", "2 mol", "1 mol", "2 mol"]],
          heads=("", r"H$_2$", r"O$_2$", r"H$_2$O"), high=[1.1, 0.95, 0.95], head=0.65)
