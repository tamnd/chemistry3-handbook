"""O2, Chapter 5, fig:acy-fischer. Acetic acid becomes ethyl acetate with an acid as the helper: six states with all their arrows."""

from _o2_05 import IN, OUT, TRAFFIC, corner, mark, move, page, state, step, words

from chb.figlib import FULL, figure, molecules

M = step("ethanoic-acid-and-ethanol-with-acid")
H = 3.6
#        state, left side, middle of the drawing, move or "+" for a proton, colours behind atoms
ROWS = ((1, 0.35, 7.6, "+"), (2, 7.23, 7.6, "A"), (3, 0.35, 4.55, "+"), (4, 7.88, 4.55, "L"), (5, 0.35, 1.5, "+"), (6, 7.6, 1.5, None))


@figure("o2-05-fischer-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Six states in three rows. One: acetic acid takes a proton from an ethanol molecule with an extra proton, at the oxygen atom of C=O. Two: the lone pair of ethanol "
            "goes to the carbon atom, and the C=O bond opens: move A. Three: the middle has an extra proton on the new oxygen atom; a second ethanol molecule takes it, "
            "and an OH group takes one from there. Four: a lone pair comes back from an OH group, and water leaves: move L. Five: ethyl acetate with an extra proton gives "
            "it to water. Six: ethyl acetate and a hydronium ion.")
def fischer(c):
    page(c, FULL, H)
    for k, x, y, sign in ROWS:
        _, at = state(c, M, k, x, y, bond=0.6, letters=(2,), arrows=k < 6)
        mark(c, at(7), IN, 0.23)
        mark(c, at(4), OUT, 0.23)
        words(c, x - 0.07, y + 1.15, str(k), "muted")
        if sign:
            tail = 6.4 if k % 2 else 12.8
            molecules.reaction_arrow(c, (tail - 0.3, y), "<=>", 0.6)
            if sign == "+":
                words(c, tail, y + 0.42, r"$\mathrm{H^+}$", TRAFFIC)
            else:
                move(c, sign, tail, y + 0.52, 0.2)
    corner(c, 13.35, 9.05, "acid")
