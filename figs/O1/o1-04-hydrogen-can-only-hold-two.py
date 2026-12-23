"""O1, Chapter 4, fig:psh-hydrogen-two. Why a proton that arrives must leave its old bond."""

from _o1_04 import RIGHT, WRONG, bent, lone, page, ring, state, step, under

from chb.figlib import FULL, figure

H = 1.9


@figure("o1-04-hydrogen-can-only-hold-two", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A hydroxide ion and an oxonium ion, twice. Left, with one arrow, from hydroxide to the hydrogen atom: 2 old and "
            "2 new electrons make 4 at this atom. Right, with a second arrow from the old line to oxygen: 2 new electrons, "
            "and the 2 old ones leave.")
def hydrogen_can_only_hold_two(c):
    page(c, FULL, H)
    m = step("oxonium-and-hydroxide")
    o, h = 2, 3
    d, at = state(c, m, 1, 0.5, 2.7, bond=0.95, arrows=False)
    bent(c, lone(d, m, 1, o, at(h)) + [0.08, 0.05], at(h) + [-0.2, 0.08], 0.3)
    ring(c, at(h), 0.3, WRONG, dash="dashed")
    under(c, d, "2 old + 2 new = 4 electrons at H", 0.6, WRONG)
    c.segment((6.75, 0.3), (6.75, 4.6), color="light", width=0.8)
    d, at = state(c, m, 1, 7.4, 2.7, bond=0.95)
    ring(c, at(h), 0.3, RIGHT, dash="dashed")
    under(c, d, "2 new, and the 2 old ones leave", 0.6, RIGHT)
