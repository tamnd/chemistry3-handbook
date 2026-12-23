"""O1, Chapter 1, fig:car-change-places. Ammonium cyanate and urea, with every atom and every pair of electrons."""

from _o1_01 import CENTRE, STRUT, centred, page, read

from chb.figlib import FULL, figure, molecules


@figure("o1-01-atoms-change-places", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Left, the ammonium ion, a nitrogen with four hydrogen atoms and a plus, and the cyanate ion, oxygen, carbon and nitrogen in a line with a minus. "
            "An arrow leads to urea: a carbon with a double bond to oxygen and single bonds to two NH2 groups.")
def places(c):
    page(c, FULL, 1.85)
    ammonium, cyanate, urea = read("ammonium"), read("cyanate"), read("urea")
    for a in "HCNO":
        n = sum((m.with_hydrogens().atoms[k].symbol == a) for m in (ammonium, cyanate) for k in range(len(m.with_hydrogens().atoms)))
        assert n == sum(x.symbol == a for x in urea.with_hydrogens().atoms) == {"H": 4, "C": 1, "N": 2, "O": 1}[a]
    centred(c, (1.6, 2.55), lambda cc, at: molecules.lewis(cc, ammonium, at))
    centred(c, (5.25, 2.55), lambda cc, at: molecules.lewis(cc, cyanate, at))
    c.arrow((7.35, 2.55), (8.75, 2.55), width=1.3)
    c.text((8.05, 2.95), STRUT + "warm")
    centred(c, (11.2, 2.6), lambda cc, at: molecules.lewis(cc, urea, at))
    c.text((3.4, 0.55), STRUT + "ammonium cyanate, a salt", color=CENTRE)
    c.text((11.2, 0.55), STRUT + "urea, a molecule", color=CENTRE)
