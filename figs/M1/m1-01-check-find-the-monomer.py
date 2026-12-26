"""M1, Chapter 1, fig:btl-check-find-the-monomer. Four units without names."""

from _m1_01 import Strip, page, words

from chb.figlib import FULL, figure

UNITS = ((2.6, 4.8, ["CF2", "CF2"], 0.75), (9.7, 4.8, ["C", "C2M"], 0.75),
         (4.4, 1.45, ["CO", "C", "C", "C", "C", "CO", "N", "C", "C", "C", "C", "C", "C", "N"], 0.5), (11.6, 1.45, ["O", "CM", "CO"], 0.68))


@figure("m1-01-check-find-the-monomer", size=(FULL, 2.85), kind="structure",
        alt="Four units between brackets. 1: two carbon atoms, each with two fluorine atoms. 2: a CH2 group and a carbon atom with two methyl groups. "
            "3: a long unit with two carbonyl groups with four CH2 groups between them, and two NH groups with six CH2 groups between them. 4: an oxygen atom, a CH with a methyl group, and a carbonyl group.")
def four(c):
    page(c, FULL, 2.85)
    for k, (x, y, unit, bond) in enumerate(UNITS):
        s = Strip(c, unit, x, y, bond=bond, centre=True)
        x0, y0, _, y1 = s.bracket(0, len(unit), "n", pad=0.28)
        words(c, x0 - 0.75, (y0 + y1) / 2 + 0.45, str(k + 1), "accent")
