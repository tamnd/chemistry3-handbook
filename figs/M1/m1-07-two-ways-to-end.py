"""M1, Chapter 7: two ways to end."""

from _m1_07 import page, scheme, way, words

from chb.figlib import FULL, figure


H = 3.3


@figure("m1-07-two-ways-to-end", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Upper row: two chain ends, each with a ring and a dot, face each other. Two half arrows meet between them, and one long chain comes out. Lower "
            "row: the left chain end takes a hydrogen atom from the carbon atom beside the dot of the other chain, shown by four half arrows. Out come "
            "two chains: the left one has the hydrogen atom, the right one ends in a double bond.")
def two_ways(c):
    page(c, FULL, H)
    d, at = scheme(c, "two-polystyrene-ends-join", 1, 0.45, 6.1, bond=0.74, rest=(1, 39), glow=(3, 31))
    x = way(c, d.box[2] + 0.35, 6.1, 0.8)
    scheme(c, "two-polystyrene-ends-join", 2, x + 0.4, 6.1, bond=0.74, rest=(1, 39))
    words(c, 13.4, 8.0, "joining: one chain", "mutedtext", "left")
    c.segment((0.2, 4.15), (13.4, 4.15), color="light", width=0.8)
    name = "polystyrene-end-takes-a-hydrogen-atom"
    d, at = scheme(c, name, 1, 0.45, 1.75, bond=0.74, rest=(1, 39), glow=(3, 31))
    x = way(c, d.box[2] + 0.2, 1.9, 0.7)
    scheme(c, name, 2, x + 0.35, 1.75, bond=0.74, rest=(1, 39))
    words(c, 13.4, 3.7, "handing over a hydrogen atom: two chains", "mutedtext", "left")
