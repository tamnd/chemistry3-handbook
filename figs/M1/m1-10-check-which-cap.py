"""M1, Chapter 10: check which cap."""

from _m1_10 import end_of_chain, letter, page, scheme, words

from chb.figlib import FULL, figure


H = 1.75


@figure("m1-10-check-which-cap", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three ends of polystyrene chains. The first one holds a bromine atom, the second one an oxygen atom with a nitrogen atom in a ring with four methyl groups, the third one a sulfur atom, a "
            "carbon atom with the group Z, and a second sulfur atom with a double bond.")
def which(c):
    page(c, FULL, H)
    b = 0.7
    scheme(c, end_of_chain("[Br:60]", {60: (3.15, 0.36)}), 1, 0.45, 2.1, bond=b, rest=(1,))
    scheme(c, "polystyrene-end-and-tempo", 1, 4.0, 2.1, bond=b, rest=(1,), arrows=False)
    _, at = scheme(c, end_of_chain("[S:60][C:61]([CH3:62])=[S:63]", {60: (3.15, 0.36), 61: (4.1, 0), 62: (4.1, -1), 63: (5.05, 0.36)}), 1, 9.35, 2.1, bond=b, rest=(1,))
    letter(c, at, 62, 61, "Z")
    for k, x in enumerate((1.6, 6.1, 11.2)):
        words(c, x, 0.35, str(k + 1), "mutedtext")
