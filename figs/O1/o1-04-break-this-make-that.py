"""O1, Chapter 4, fig:psh-orders. The two arrows of a step as four orders, and the drawing that they give."""

from _o1_04 import bubble, page, state, step, way, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o1-04-break-this-make-that", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ammonia and chloromethane with two numbered arrows. Arrow 1 says: take a lone pair from N, make a line from N to C. Arrow 2 "
            "says: take the line from C to Cl away, leave the pair at Cl. Below, the product after both orders: an ion with four "
            "bonds at nitrogen and a plus sign, and a chloride ion.")
def orders(c):
    page(c, FULL, H)
    m = step("ammonia-and-chloromethane")
    d, _ = state(c, m, 1, 0.4, 5.3, bond=1.15, letters=(5,))
    words(c, 2.75, 5.85, "1", "accent")
    words(c, 4.95, 5.95, "2", "accent")
    bubble(c, 6.9, 5.5, 13.2, 6.7, ["Arrow 1: take a lone pair from N,", "and make a line from N to C."], "#1D4ED8")
    bubble(c, 6.9, 3.95, 13.2, 5.15, ["Arrow 2: take away the line C to Cl,", "and leave its pair at Cl."], "#B45309")
    c.segment((0.2, 3.35), (13.2, 3.35), color="light", width=0.8)
    words(c, 0.4, 1.7, "After both orders:", pos="right")
    x = way(c, 4.0, 1.7, 0.9)
    state(c, m, 2, x + 0.5, 1.7, bond=1.15, letters=(5,))
