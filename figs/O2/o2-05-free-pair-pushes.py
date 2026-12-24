"""O2, Chapter 5, fig:acy-free-pair. The gift of the neighbour's pair, for N, O, S and Cl. The bars are an order and no numbers."""

from _o2_05 import FLAT, general, page, words

from chb.figlib import FULL, figure, molecules, tint

H = 3.55
#        symbol, name, length of the bar, word, SMILES left, SMILES right
ROWS = (("N", "nitrogen", 3.0, "much", "[NH2:4]", "[NH2+:4]"),
        ("O", "oxygen", 1.9, "some", "[O:4][CH3:5]", "[O+:4][CH3:5]"),
        ("S", "sulfur", 0.9, "little", "[S:4][CH3:5]", "[S+:4][CH3:5]"),
        ("Cl", "chlorine", 0.45, "hardly", "[Cl:4]", "[Cl+:4]"))


@figure("o2-05-free-pair-pushes", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four rows, for nitrogen, oxygen, sulfur and chlorine beside a C=O. Left the usual drawing with a lone pair at the neighbour; two arrows show how the pair moves "
            "to the carbon atom and a pair of the C=O goes to oxygen. Right the second drawing, with a double bond to the neighbour, a plus sign there and a "
            "minus sign at oxygen. The bars say how much the second drawing counts: nitrogen much, oxygen some, sulfur little, chlorine hardly.")
def gift(c):
    page(c, FULL, H)
    words(c, 10.05, 8.75, "how much the second drawing counts", pos="center")
    for k, (_, name, bar, say, one, two) in enumerate(ROWS):
        y = 7.35 - 2.1 * k
        words(c, 0.1, y - 0.1, name, pos="right")
        names = {1: "R"} | ({5: "R"} if ":5]" in one else {})
        general(c, "[CH3:1][C:2](=[O:3])" + one, FLAT, 1.75, y, names, None, (4,), (((4,), (4, 2)), ((2, 3), (3,))), bond=0.78)
        molecules.reaction_arrow(c, (4.35, y), "<->", 0.8)
        general(c, "[CH3:1][C:2]([O-:3])=" + two, FLAT, 5.5, y, names, None, (3,), bond=0.78)
        c.rounded_rect(8.4, y - 0.2, 8.4 + bar, y + 0.2, 0.06, fill=tint("accent", 0.55), color="accent", width=0.8)
        words(c, 8.4 + bar + 0.2, y, say, pos="right")
        if k:
            c.segment((0.1, y + 1.12), (13.3, y + 1.12), color="light", width=0.6)
