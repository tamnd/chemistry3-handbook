"""F4, Chapter 11, fig:han-alanine. L-Alanine: the nitrogen wins in the first round, and COOH beats CH3 in the second."""

from _f4_11 import SMILES, centre, of_groups, order, page, ranked, tournament

from chb.figlib import FULL, figure

COLOURS = "real"
NAMES = ("NH2", "COOH", "CH3", "H")


@figure("f4-11-tournament-alanine", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="A carbon atom with four groups, and beside it a table with four rows. Nitrogen has rank 1. The two carbon atoms are equal in the first sphere. In the second, COOH has O, O, O and rank 2, and CH3 has H, H, H and rank 3. Hydrogen has rank 4.")
def tournament_alanine(c):
    page(c, FULL, 1.6)
    assert tuple(order(NAMES)) == NAMES
    centre(c, (3.0, 2.05), {"NH2": (90, "-"), "COOH": (0, "-"), "CH3": (180, "-"), "H": (270, "-")}, size=0.95)
    tournament(c, (7.0, 2.95), ranked(of_groups(*(SMILES[k] for k in NAMES)), 1), NAMES, start=1.6)
