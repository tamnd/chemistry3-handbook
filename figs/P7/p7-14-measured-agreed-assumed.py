"""P7, Chapter 14, fig:abs-measured-agreed-assumed. Ten sentences and three kinds."""

from _p7 import page
from _p7_14 import CLUSTER, COUPLES, words

from chb.figlib import FULL, MARK, figure

LINES = ((r"tearing the electron from a hydrogen atom costs 13.598 eV", 0), ("hydrogen has 0 V at each temperature", 1), ("zinc lies 0.76 V below hydrogen", 0),
         (r"a proton gains 1104.5 kJ/mol in water", 2), ("a face of silver has a work function of 4.26 eV", 0), ("an electron at rest has no energy and no entropy", 1),
         ("silicon has the same levels in water as in empty space", 2), (r"$\mathrm{H^+}$ and $\mathrm{Cl^-}$ together gain 1409 kJ/mol in water", 0),
         ("a standard solution has 1 mol/L, and a standard gas 1 bar", 1), ("large ions with + and − hold water equally", 2))
assert [sum(k == n for _, k in LINES) for n in range(3)] == [4, 3, 3] and round(COUPLES["Zn"], 2) == -0.76 and CLUSTER == -1104.5


@figure("p7-14-measured-agreed-assumed", size=(FULL, 3.1), kind="map",
        alt="A table of ten sentences with a mark in one of three columns. Measured: 13.598 electronvolts for a hydrogen atom, zinc 0.76 volts below hydrogen, 4.26 for silver, 1409 for both ions together. "
            "Agreed: hydrogen has 0 volts, an electron at rest has no energy and no entropy, the standard state. Assumed: the share of one proton, the levels of silicon in water, equal pulls of large ions.")
def sort(c):
    page(c, FULL, 3.1)
    top, step = 7.45, 0.68
    words(c, (0.3, 8.55, 10.35, 11.95), ("Sentence", "measured", "agreed", "assumed"), tuple((t, "", "", "") for t, _ in LINES), top, step, 13.3)
    for n, (_, k) in enumerate(LINES):
        c.circle(((9.22, 10.9, 12.62)[k], top - 0.32 - step * (n + 0.5)), 0.1, color="accent", fill="accent", layer=MARK)
