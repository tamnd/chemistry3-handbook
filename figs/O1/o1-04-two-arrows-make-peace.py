"""O1, Chapter 4, fig:psh-two-arrows. Hydroxide and chloromethane with both arrows."""

from _o1_04 import page, state, step, under, way

from chb.figlib import FULL, figure

H = 1.4


@figure("o1-04-two-arrows-make-peace", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A hydroxide ion and chloromethane with two arrows, one from oxygen to carbon and one from the line between "
            "carbon and chlorine to chlorine. Then methanol and a chloride ion. Carbon has four lines and 8 electrons on both "
            "sides.")
def two_arrows_make_peace(c):
    page(c, FULL, H)
    y = 1.95
    m = step("hydroxide-and-chloromethane")
    for s, n in ((0, 3), (1, 3)):
        assert m.states[s].mol._around(m.states[s].index[n]) == 8
    d, _ = state(c, m, 1, 0.5, y, bond=1.1, letters=(3,))
    under(c, d, "C: four lines, 8 electrons", 0.7)
    x = way(c, d.box[2] + 0.5, y)
    e, _ = state(c, m, 2, x + 0.5, y, bond=1.1, letters=(3,))
    under(c, e, "C: four lines, 8 electrons", 0.7)
