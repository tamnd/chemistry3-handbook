"""O1, Chapter 4, fig:psh-ammonium. Ammonia takes a proton from the oxonium ion, with the count of the electrons."""

from _o1_04 import outer, page, state, step, under, way, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-04-ammonia-meets-acid", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ammonia and the oxonium ion with two arrows, from the lone pair of nitrogen to a hydrogen atom and from the bond of this "
            "hydrogen atom to oxygen. Then the ammonium ion and water. Under each side: 8 and 8 electrons, charge plus 1.")
def ammonia(c):
    page(c, FULL, H)
    m = step("ammonia-and-oxonium")
    assert [outer(s.mol) for s in m.states] == [16, 16] and [s.mol.charge for s in m.states] == [1, 1]
    y = 2.6
    d, _ = state(c, m, 1, 0.4, y, bond=1.1)
    under(c, d, "8 + 8 electrons, charge $+1$", 0.65)
    x = way(c, d.box[2] + 0.4, y, 1.0)
    e, _ = state(c, m, 2, x + 0.45, y, bond=1.1)
    words(c, (e.box[0] + e.box[2]) / 2, d.box[1] - 0.65, "8 + 8 electrons, charge $+1$", "mutedtext")
