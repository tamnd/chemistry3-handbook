"""O1, Chapter 10, fig:alk-hydrogen-moves. 3-Methylbut-1-ene and hydrogen chloride: the four states of the record."""

from _o1_10 import GREY, HIGH, LOW, page, ring, state, step, under, way, words

from chb.figlib import FULL, figure

H = 3.5


@figure("o1-10-hydrogen-moves-over", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states. First, 3-methylbut-1-ene and hydrogen chloride with two arrows. Second, a cation with the plus sign beside the branched carbon atom, "
            "secondary, and an arrow from the bond of a hydrogen atom to the poor place. Third, the hydrogen atom has moved and the plus sign is on "
            "the branched carbon atom, tertiary; the chloride ion comes. Fourth, 2-chloro-2-methylbutane.")
def moves(c):
    page(c, FULL, H)
    m = step("3-methylbut-1-ene-and-hydrogen-chloride")
    assert len({s.mol.charge for s in m.states}) == 1
    show = (1, 2, 3, 4, 5)
    d, _ = state(c, m, 1, 0.1, 6.7, bond=0.95, letters=show)
    way(c, 5.5, 6.6, 1.0)
    words(c, 6.0, 6.95, "step 1")
    d, at = state(c, m, 2, 7.0, 6.85, bond=0.93, letters=show)
    ring(c, at(4) + [0.05, 0.02], 0.4, HIGH, dash="dashed")
    words(c, 11.2, 5.35, "secondary", HIGH)
    way(c, 0.4, 2.3, 1.0)
    words(c, 1.05, 2.65, "the H moves")
    d, at = state(c, m, 3, 2.2, 2.3, bond=0.95, letters=show)
    ring(c, at(2) + [0.05, 0.02], 0.4, LOW, dash="dashed")
    words(c, 3.6, 0.45, "tertiary, lower", LOW)
    way(c, 7.3, 2.3, 1.0)
    words(c, 7.8, 2.65, "step 2")
    d, _ = state(c, m, 4, 8.6, 2.4, bond=0.93, letters=show)
    under(c, d, "2-chloro-2-methylbutane", 0.4, GREY)
