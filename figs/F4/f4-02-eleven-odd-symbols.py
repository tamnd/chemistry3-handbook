"""F4, Chapter 2, fig:sym-eleven. The periodic table with the eleven symbols that the English name does not explain."""

from _f4_signs import NAME, odd

from chb.figlib import FULL, figure, ptable

ODD = [s for s in NAME if odd(s)]
assert ODD == ["Na", "K", "Fe", "Cu", "Ag", "Sn", "Sb", "W", "Au", "Hg", "Pb"]


@figure("f4-02-eleven-odd-symbols", size=(FULL, 3.2), kind="periodic-table",
        alt="The periodic table. Eleven cells are coloured: Na, K, Fe, Cu, Ag, Sn, Sb, W, Au, Hg and Pb. The letters of "
            "these symbols do not come from the English name.")
def eleven_odd_symbols(c):
    ptable.ptable(c, colours=dict.fromkeys(ODD, "#8FC4C1"))
