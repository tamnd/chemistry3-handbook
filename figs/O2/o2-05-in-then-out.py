"""O2, Chapter 5, fig:acy-in-then-out. Ethyl acetate and hydroxide: in (move A), a middle, out (move L)."""

from _o2_05 import CENTRE, IN, OUT, corner, mark, move, page, ring, state, step, words

from chb.figlib import FULL, figure, molecules

M = step("hydroxide-and-ethyl-acetate")
H = 2.0


@figure("o2-05-in-then-out", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three states of ethyl acetate with a hydroxide ion. Left: an arrow goes from the lone pair of hydroxide to the carbon atom of C=O, and a second arrow "
            "goes from the C=O bond up to its oxygen atom: move A. Middle: the carbon atom has four single bonds, to OH, CH3, the oxygen atom with a minus "
            "sign and OCH2CH3. An arrow brings the pair back to the C=O and one takes the bond to the OCH2CH3 group away: move L. Right: acetic acid and an "
            "ethoxide ion.")
def in_then_out(c):
    page(c, FULL, H)
    y = 2.9
    for k, x, bond, arrows in ((1, 0.1, 0.68, True), (2, 5.3, 0.74, True), (3, 9.6, 0.58, False)):
        _, at = state(c, M, k, x, y, bond=bond, letters=(3,), arrows=arrows)
        ring(c, at(4), CENTRE, 0.16, 0.9)
        mark(c, at(2), IN)
        mark(c, at(6), OUT)
    for x, letter in ((4.35, "A"), (8.65, "L")):
        molecules.reaction_arrow(c, (x, y), "<=>", 0.75)
        move(c, letter, x + 0.38, y + 0.55)
    for x, t in ((2.2, "in"), (6.8, "all four are there"), (11.3, "out")):
        words(c, x, 1.05, t)
    corner(c, 13.35, 4.98, "base")
    words(c, 0.2, 0.3, "blue: comes in", IN, "right")
    words(c, 6.9, 0.3, "ring: the carbon atom of C=O", CENTRE)
    words(c, 13.3, 0.3, "brown: goes out", OUT, "left")
