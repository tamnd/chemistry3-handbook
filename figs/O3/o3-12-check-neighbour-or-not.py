"""O3, Chapter 12: check neighbour or not."""

from _o3_12_draw import FULL, page, ACID, molecules, put, words, figure


@figure("o3-12-check-neighbour-or-not", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Five numbered structures of esters. 1 is aspirin, with its acid group beside the ester. 2 has the acid group on "
            "the far side of the ring. 3 has no acid group. In 4 the acid group and the ester are on the same side of a "
            "double bond, in 5 on opposite sides.")
def check_neighbour_or_not(c):
    page(c, FULL, 3.0)
    NAMES = ("aspirin", "4-acetoxybenzoic-acid", "phenyl-acetate", "monomethyl-cis-butenedioate", "monomethyl-trans-butenedioate")
    for k, (name, x, y) in enumerate(zip(NAMES, (0.7, 4.8, 10.05, 2.6, 8.2), (5.6, 5.6, 5.6, 1.75, 1.75), strict=True)):
        mol = molecules.structure(f"structures/{name}.yaml")
        put(c, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.72), x, y)
        words(c, x - 0.35, y + 1.2, str(k + 1), ACID)
