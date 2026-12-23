"""O1, Chapter 13, fig:oxy-error. A wrong drawing: bromide pushes a hydroxide ion out of ethanol."""

from _o1_13 import WRONG, aim, bent, cross, page, record, ring, way, words

from chb.figlib import FULL, figure, molecules

W, H = 0.9 * FULL, 1.45


@figure("o1-13-error-oh-leaves", size=(W, H), aspect="auto", kind="mechanism",
        alt="A wrong drawing. A red arrow goes from a bromide ion to the carbon atom of ethanol, and another one from the bond between carbon and oxygen to "
            "the oxygen atom. On the right stand bromoethane and a hydroxide ion, with a dashed ring round the hydroxide ion. The reaction arrow is crossed out.")
def error_oh_leaves(c):
    page(c, W, H)
    y = 1.75
    b = 0.9
    molecules.skeletal(c, record("bromide"), at=(0.75, y), pairs="all")
    c.fixed = 1.0
    d = aim(c, record("ethanol"), 2, (3.1, y), 3, 0, bond=b, letters=(2,))
    assert len(d.at) == 3
    bent(c, (1.15, y - 0.08), (2.88, y - 0.2), -0.45, WRONG)
    bent(c, (3.62, y + 0.06), (3.98, y + 0.24), 0.42, WRONG)
    way(c, 5.35, y, 1.1, "mutedtext")
    cross(c, 5.88, y, 0.24)
    aim(c, record("bromoethane"), 2, (8.3, y), 3, 180, bond=b)
    x = 10.75
    words(c, x, y, r"$\mathrm{HO^-}$", WRONG)
    ring(c, (x, y), 0.62, WRONG, 1.2, "dashed")
    words(c, x, 0.55, "a strong base", WRONG)
    words(c, 9.45, y, "$+$")
