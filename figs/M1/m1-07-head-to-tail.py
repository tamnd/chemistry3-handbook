"""M1, Chapter 7: head to tail."""

from _m1_07 import WRONG_WAY, cross, hook, page, scheme, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-head-to-tail", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: a chain whose dot stands at the carbon atom that carries a ring; the words say that the electron can spread into the ring. Right, crossed out: a "
            "chain whose dot stands on a CH2 group, and the last two rings are neighbours.")
def head_to_tail(c):
    page(c, FULL, H)
    d, _ = scheme(c, "polystyrene-end-and-styrene", 2, 1.1, 2.75, bond=0.7, rest=(1,), glow=(22,))
    words(c, 3.2, 5.2, "beside the ring")
    words(c, 3.2, 0.35, "The electron can spread into the ring.", "mutedtext")
    hook(c, 6.2, 5.15)
    c.segment((6.95, 0.3), (6.95, 5.3), color="light", width=0.8)
    e, at = scheme(c, WRONG_WAY, 1, 8.1, 2.75, bond=0.7, rest=(1,), glow=(23,), letters=(23,))
    words(c, 10.0, 5.2, r"on a CH$_2$ group")
    words(c, 10.0, 0.35, "Here it cannot spread.", "mutedtext")
    cross(c, 13.0, 5.15)
