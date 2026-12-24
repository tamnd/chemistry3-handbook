"""O2, Chapter 10, fig:dir-moves-around. The chain of four carbon atoms changes: a hydrogen atom moves over with its pair."""

from _o2 import cross, page, state
from _o2_10 import GREY, OUT, Ring, arrow, chain, say, umbrella

from chb.figlib import FULL, figure, molecules

H = 3.2


@figure("o2-10-alkyl-moves-around", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above: the cation with the plus at the end of its chain, a curved arrow from the bond C-H to this end, and then the cation with three CH3 groups around the plus. The hydrogen atom that moves has a ring around it. "
            "Below: benzene gives the product with C(CH3)3 on the ring. The product with the unchanged chain stands beside it, crossed out.")
def moves(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/hydrogen-moves-to-a-neighbour.yaml")
    _, a = state(c, m, 1, 0.3, 6.3, bond=1.05, letters="all")
    c.circle(a(5), 0.27, color=OUT, width=1.0)
    arrow(c, (5.0, 6.2), (6.6, 6.2), "H moves")
    _, b = state(c, m, 2, 7.1, 6.3, bond=1.05, letters="all")
    c.circle(b(5), 0.27, color=OUT, width=1.0)
    say(c, 10.55, 6.7, "the plus now has", pos="right")
    say(c, 10.55, 6.2, "three neighbours", pos="right")
    c.segment((0.2, 4.1), (13.2, 4.1), color="light", width=0.8)
    Ring(c, 1.2, 1.9, 0.6)
    arrow(c, (2.3, 1.9), (3.9, 1.9), "both together")
    r = Ring(c, 5.4, 1.5, 0.6)
    umbrella(c, r, 1, OUT, 1.3)
    say(c, 6.6, 1.5, "what you get", pos="right")
    r = Ring(c, 10.6, 1.5, 0.6, colour=GREY)
    chain(c, r, 1, 1, colour=GREY)
    cross(c, 11.75, 1.05, 0.2)
    say(c, 11.4, 0.45, "not this one", colour=GREY)
