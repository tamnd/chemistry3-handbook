"""O1, Chapter 4, fig:psh-mix-judge. Three drawings of a molecule with two O-H groups and a hydroxide ion."""

from _o1_04 import bent, lone, page, state, step, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o1-04-mixed-judge", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three drawings A, B and C of a benzene ring with an O-H group at one corner and a chain of two carbon atoms with an O-H group at the "
            "opposite corner, and a hydroxide ion. In A and B two arrows move the proton of one of the two O-H groups to the hydroxide ion: in A "
            "the one at the ring, in B the one at the chain. In C the first arrow is that of A, and the second goes from the line between the "
            "ring and oxygen to oxygen.")
def judge(c):
    page(c, FULL, H)
    ring, chain = step("phenol-end-and-hydroxide"), step("alcohol-end-and-hydroxide")
    for t, m, x, y in (("A", ring, 3.0, 6.25), ("B", chain, 0.9, 3.75), ("C", ring, 3.0, 1.2)):
        words(c, 0.35, y + 0.8, t, "accent")
        d, at = state(c, m, 1, x, y, bond=0.8, arrows=t != "C")
        if t == "C":
            bent(c, lone(d, m, 1, 13, at(8)) + [-0.08, 0.0], at(8) + [0.2, 0.06], 0.3)
            bent(c, (at(1) + at(7)) / 2 + [0.0, -0.08], at(7) + [0.02, -0.26], -0.5)
