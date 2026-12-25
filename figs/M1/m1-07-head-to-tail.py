"""M1, Chapter 7: head to tail."""

from _m1_07 import WRONG_WAY, cross, hook, page, scheme, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-07-head-to-tail", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: a chain whose dot stands at the carbon atom that carries a ring; the words say that the electron can spread into the ring. Right, crossed out: a "
            "chain whose dot stands on a CH2 group, and the last two rings are neighbours.")
def head_to_tail(c):
    page(c, FULL, H)
    d, _ = scheme(c, "polystyrene-end-and-styrene", 2, 0.9, 2.75, bond=0.84, rest=(1,), glow=(22,))
    words(c, 3.2, 4.75, "beside the ring")
    words(c, 3.2, 0.35, "The electron can spread into the ring.", "mutedtext")
    hook(c, 6.2, 4.7)
    c.segment((6.95, 0.3), (6.95, 4.85), color="light", width=0.8)
    e, at = scheme(c, WRONG_WAY, 1, 7.6, 2.75, bond=0.84, rest=(1,), glow=(23,), letters=(23,))
    words(c, 10.0, 4.75, r"on a CH$_2$ group")
    words(c, 10.0, 0.35, "Here it cannot spread.", "mutedtext")
    cross(c, 13.0, 4.7)
