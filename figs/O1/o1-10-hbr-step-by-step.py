"""O1, Chapter 10, fig:alk-hbr-steps. Propene and hydrogen bromide: the three states of the record."""

from _o1_10 import GREY, POOR, page, ring, state, step, under, way, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-10-hbr-step-by-step", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three states. Propene with hydrogen bromide and two curved arrows: from the double bond to hydrogen and from the H to Br bond to bromine. After "
            "step 1, the slow one, a cation with a plus sign in the middle and a bromide ion, with an arrow from a lone pair to the middle carbon atom. "
            "After step 2, 2-bromopropane.")
def steps(c):
    page(c, FULL, H)
    m = step("propene-and-hydrogen-bromide")
    assert len({s.mol.charge for s in m.states}) == 1
    d, _ = state(c, m, 1, 0.2, 2.45, bond=0.96, letters=(1, 2, 3))
    under(c, d, "one molecule of each")
    x = way(c, 4.75, 2.3, 0.95)
    words(c, x - 0.48, 2.65, "step 1")
    words(c, x - 0.48, 1.93, "slow", GREY)
    d, at = state(c, m, 2, 5.95, 2.45, bond=0.96, letters=(1, 2, 3))
    ring(c, at(2) + [0.02, 0.0], 0.42, POOR, dash="dashed")
    under(c, d, "cation and bromide ion")
    x = way(c, 9.0, 2.3, 0.95)
    words(c, x - 0.48, 2.65, "step 2")
    words(c, x - 0.48, 1.93, "fast", GREY)
    d, _ = state(c, m, 3, 10.2, 2.45, bond=0.96, letters=(1, 2, 3))
    under(c, d, "2-bromopropane")
