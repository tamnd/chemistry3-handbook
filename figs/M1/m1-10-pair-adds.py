"""M1, Chapter 10: pair adds."""

from _m1_10 import page, scheme, way, words

from chb.figlib import FULL, figure


H = 1.7


@figure("m1-10-pair-adds", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A chain that begins with a wavy line and ends in a carbon atom with a ring, a lone pair and a minus charge, and beside it styrene. One full arrow "
            "goes from the pair to the CH2 group, a second one from the double bond to the carbon atom beside the ring. Right: the chain, one unit longer.")
def pair_adds(c):
    page(c, FULL, H)
    name = "polystyrene-anion-and-styrene"
    d, at = scheme(c, name, 1, 0.45, 2.35, bond=0.82, rest=(1,), glow=(3,), pairs=(3,))
    x = way(c, d.box[2] + 0.25, 2.5, 0.8)
    e, _ = scheme(c, name, 2, x + 0.45, 2.35, bond=0.82, rest=(1,), glow=(22,), pairs=(22,))
    words(c, (d.box[0] + at(3)[0]) / 2, 0.35, "living end")
    words(c, at(22)[0], 0.35, "monomer")
    words(c, (e.box[0] + e.box[2]) / 2, 0.35, "living end, one unit longer")
