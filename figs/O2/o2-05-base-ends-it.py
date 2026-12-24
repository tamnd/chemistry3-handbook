"""O2, Chapter 5, fig:acy-base-ends-it. Ethyl acetate and hydroxide: A and L both ways, and then a proton that does not come back."""

from _o2_05 import IN, OUT, TRAFFIC, corner, mark, move, page, state, step, words

from chb.figlib import FULL, figure, molecules

M = step("hydroxide-and-ethyl-acetate")
H = 2.75


@figure("o2-05-base-ends-it", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states in two rows. One: hydroxide goes to the carbon atom of C=O in ethyl acetate: move A. Two: the middle, with four single bonds; the pair comes back and "
            "ethoxide leaves: move L. Three: acetic acid and an ethoxide ion; the ethoxide takes the proton of the acid. The arrow to state four is a single one. Four: an "
            "acetate ion and ethanol.")
def base(c):
    page(c, FULL, H)
    for k, x, y in ((1, 0.45, 5.35), (2, 7.85, 5.35), (3, 0.45, 1.75), (4, 7.85, 1.75)):
        _, at = state(c, M, k, x, y, bond=0.72, letters=(3,), arrows=k < 4)
        mark(c, at(2), IN)
        mark(c, at(6), OUT)
        words(c, x - 0.17, y + 1.1, str(k), "muted")
    molecules.reaction_arrow(c, (5.95, 5.2), "<=>", 0.9)
    move(c, "A", 6.4, 5.8)
    molecules.reaction_arrow(c, (12.1, 5.2), "<=>", 0.9)
    move(c, "L", 12.55, 5.8)
    c.path([(6.1, 1.65), (7.3, 1.65)], width=1.3, arrow="->")
    words(c, 6.65, 2.05, r"$\mathrm{H^+}$", TRAFFIC)
    words(c, 6.65, 1.2, "one way")
    corner(c, 13.35, 6.9, "base")
