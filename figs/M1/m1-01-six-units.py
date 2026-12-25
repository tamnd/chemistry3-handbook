"""M1, Chapter 1, fig:btl-six-units. The repeat units of six plastics."""

from _m1_01 import LEAN, PC, PE, PET, PP, PS, PVC, R3, Strip, page, words

from chb.figlib import FULL, figure


@figure("m1-01-six-units", size=(FULL, 3.35), kind="structure",
        alt="Six repeat units between brackets. Top: polyethylene with two carbon atoms, polypropylene with a methyl branch, poly(vinyl chloride) with a chlorine atom, polystyrene with a ring. "
            "Bottom: poly(ethylene terephthalate) and polycarbonate, which have rings and oxygen atoms in the chain.")
def six(c):
    page(c, FULL, 3.35)
    for x, unit, t in ((1.8, PE, "polyethylene"), (5.0, PP, "polypropylene"), (8.4, PVC, "poly(vinyl chloride)"), (11.7, PS, "polystyrene")):
        s = Strip(c, unit, x - 1.5 * R3 * 0.72, 5.65, bond=0.72)
        s.bracket(0, 2, "n", pad=0.28)
        words(c, x, 4.2, t)
    for x, unit, turn, t in ((3.3, PET, LEAN, "poly(ethylene terephthalate)"), (10.0, PC, 0.0, "a polycarbonate")):
        s = Strip(c, unit, x, 2.05, bond=0.6, turn=turn, centre=True)
        s.bracket(0, len(unit), "n", pad=0.28)
        words(c, x, 0.4, t)
