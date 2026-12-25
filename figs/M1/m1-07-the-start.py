"""M1, Chapter 7: the start."""

from _m1_07 import page, scheme, way, words

from chb.figlib import FULL, figure


H = 1.75


@figure("m1-07-the-start", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The radical of AIBN and a molecule of styrene. One half arrow goes from the dot of the radical to the gap between the two, one from the double "
            "bond to the same gap, and one from the double bond to the carbon atom with the ring. Right: the two are joined, and the dot stands at the "
            "carbon atom beside the ring.")
def the_start(c):
    page(c, FULL, H)
    d, at = scheme(c, "aibn-radical-and-styrene", 1, 0.35, 2.4, bond=0.86, glow=(1,))
    x = way(c, d.box[2] + 0.35, 2.4, 0.9)
    e, to = scheme(c, "aibn-radical-and-styrene", 2, x + 0.45, 2.4, bond=0.86, glow=(22,))
    words(c, at(1)[0], 0.4, "radical")
    words(c, at(22)[0], 0.4, "styrene")
    words(c, to(22)[0] + 0.45, to(22)[1] + 0.55, "beside the ring", "mutedtext", "right")
    words(c, (e.box[0] + e.box[2]) / 2, 0.4, "a chain with one unit")
