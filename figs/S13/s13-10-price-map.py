"""S13, Chapter 10, fig:tre-price-map. The first ionization energies on the whole table, from data/P1/moore-1958."""

from _s13_10 import PRICE

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

STEPS = (3, 5, 7, 9, 12, 16, 25)
assert min(PRICE, key=PRICE.get) == "Cs" and max(PRICE, key=PRICE.get) == "He" and 3 < PRICE["Cs"] < 4 and 24 < PRICE["He"] < 25


@figure("s13-10-price-map", size=(FULL, 3.4), kind="periodic-table",
        alt="The periodic table coloured by the first ionization energy in six steps from 3 to 25 electronvolts. The palest cells are at the lower left: caesium 3.9, rubidium 4.2, potassium 4.3. "
            "The darkest are at the upper right: helium 24.6, neon 21.6, fluorine 17.4. Between them the colour gets darker to the right and upward.")
def prices(c):
    ch.ptable(c, PRICE, STEPS, "first ionization energy (eV)")
