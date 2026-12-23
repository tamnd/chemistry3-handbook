"""O1, Chapter 10, fig:alk-first-arrow. The pair of the pi bond becomes a bond to a proton."""

from _o1_10 import POOR, RICH, page, ring, state, step, tint, way, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-10-first-arrow", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ethene with a proton above it. A curved arrow goes from the second line of the double bond to the proton. After it, the left carbon atom has "
            "three hydrogen atoms, and the right one has two, a plus sign and a dashed blue ring with the words: 6 electrons here.")
def first(c):
    page(c, FULL, H)
    m = step("ethene-and-proton")
    d, at = state(c, m, 1, 0.9, 2.5, bond=1.35, letters=(1, 2))
    p = (at(1) + at(2)) / 2
    words(c, p[0], p[1] - 0.95, "the pair of the cloud", RICH)
    x = way(c, d.box[2] + 0.9, 2.5, 1.2)
    _, at = state(c, m, 2, x + 0.9, 2.5, bond=1.35, letters=(1, 2))
    q = at(2)
    ring(c, q + [0.12, 0.02], 0.56, POOR, dash="dashed")
    words(c, q[0] + 0.1, q[1] - 0.95, "6 electrons here", POOR)
    words(c, at(1)[0] + 0.15, at(1)[1] + 0.85, "the new bond", RICH, "right")
