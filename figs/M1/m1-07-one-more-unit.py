"""M1, Chapter 7: one more unit."""

from _m1_07 import page, scheme, way, words

from chb.figlib import FULL, figure


H = 1.6


@figure("m1-07-one-more-unit", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A chain that begins with a wavy line and ends in a carbon atom with a ring and a dot, and beside it styrene. Three half arrows make the new bond "
            "and leave one electron beside the ring of the new unit. Right: the same chain with two rings, and the dot again at its end.")
def one_more(c):
    page(c, FULL, H)
    name = "polystyrene-end-and-styrene"
    d, at = scheme(c, name, 1, 0.45, 2.15, bond=0.84, rest=(1,), glow=(3,))
    x = way(c, d.box[2] + 0.3, 2.3, 0.9)
    e, to = scheme(c, name, 2, x + 0.5, 2.15, bond=0.84, rest=(1,), glow=(22,))
    words(c, (d.box[0] + at(3)[0]) / 2, 0.35, "living end")
    words(c, at(22)[0], 0.35, "monomer")
    words(c, (e.box[0] + e.box[2]) / 2, 0.35, "living end, one unit longer")
