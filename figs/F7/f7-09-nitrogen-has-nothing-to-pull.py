"""F7, Chapter 9, fig:see-nitrogen. The vibration of nitrogen and of hydrogen chloride at three moments, with the dipole arrow."""

from _f7 import page
from _f7_09 import formula, pair, pull

from chb.figlib import FULL, figure


@figure("f7-09-nitrogen-has-nothing-to-pull", size=(FULL, 2.5), kind="drawing",
        alt="Nitrogen and hydrogen chloride, each at three moments: bond short, bond at rest, bond long. Nitrogen has no dipole arrow at any moment. In hydrogen chloride the arrow from chlorine to hydrogen is there at each moment, and it gets longer with the bond.")
def two(c):
    page(c, FULL, 2.5)
    for x, words in ((3.9, "bond short"), (7.4, "at rest"), (10.9, "bond long")):
        c.text((x, 5.95), words, size="small", color="mutedtext")
    for name, symbols, y, charge in (("N2", "NN", 4.7, 0.0), ("HCl", ("Cl", "H"), 2.4, 0.85)):
        c.label((1.1, y), formula(name), pos="center")
        for x, long in ((3.9, 0.85), (7.4, 1.15), (10.9, 1.45)):
            pair(c, (x, y), symbols, long=long, r=0.36)
            pull(c, (x, y - 0.85), (1, 0), charge * long)
    c.text((7.4, 0.55), "the ring stands for: no dipole moment", size="small", color="mutedtext")
