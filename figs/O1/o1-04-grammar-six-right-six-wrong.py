"""O1, Chapter 4, fig:psh-grammar. Six arrows that say something, and six that do not."""

import numpy as np

from _o1_04 import WRONG, bent, cross, hook, lone, page, state, step, words

from chb.figlib import FULL, figure

H = 3.15
GOOD = [("ammonia-and-oxonium", 0.62, ()), ("ethene-and-proton", 0.85, (1, 2)), ("tertiary-chloride-opens", 0.7, ()),
        ("chloride-and-tertiary-cation", 0.7, ()), ("protonated-methanal-two-drawings", 0.95, (1,)),
        ("hydroxide-and-chloromethane", 0.62, (3,))]


@figure("o1-04-grammar-six-right-six-wrong", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Twelve small drawings. Six are right: an arrow from a lone pair to a hydrogen atom that lets its bond go, from a double "
            "bond to a proton, from a line to chlorine, from chloride to a carbon atom with a plus sign, from a lone pair to the "
            "place beside it, and from hydroxide to carbon with a second arrow. Six are wrong: an arrow from a proton, one from "
            "a carbon atom with a plus sign, one that ends in the empty paper, one that starts in the empty paper, one from "
            "ammonia to nitrogen that already has four bonds, and one from a hydrogen atom to another hydrogen atom.")
def grammar(c):
    page(c, FULL, H)
    c.segment((6.75, 0.2), (6.75, 7.8), color="muted", width=0.8)
    hook(c, 0.35, 7.55)
    words(c, 0.8, 7.55, "six that say something", pos="right")
    cross(c, 7.15, 7.55)
    words(c, 7.6, 7.55, "six that do not", pos="right")
    where = [(col, 6.0 - 2.35 * row) for row in range(3) for col in (0.35, 3.7)]
    for (name, b, letters), (x, y) in zip(GOOD, [*where[:5], (2.95, where[5][1])], strict=True):
        state(c, step(name), 1, x, y, bond=b, letters=letters)

    def wrong(p, q, rise=0.35):
        bent(c, p, q, rise, WRONG, width=1.1)

    at_ = [(x + 6.85, y) for x, y in where]
    m = step("ammonia-and-oxonium")
    d, at = state(c, m, 1, *at_[0], bond=0.62, arrows=False)
    wrong(at(5) + [-0.18, 0.1], at(2) + [0.3, 0.1], -0.3)                       # from the proton
    m = step("chloride-and-tertiary-cation")
    d, at = state(c, m, 1, *at_[1], bond=0.7, arrows=False)
    wrong(at(2) + [-0.2, 0.08], lone(d, m, 1, 5, at(2)) + [0.1, 0.05], -0.3)    # from the plus sign
    m = step("tertiary-chloride-opens")
    d, at = state(c, m, 1, *at_[2], bond=0.7, arrows=False)
    wrong((at(2) + at(5)) / 2 + [0, 0.07], at(5) + [0.65, 0.95], -0.25)         # into the empty paper
    m = step("ethene-and-proton")
    d, at = state(c, m, 1, *at_[3], bond=0.85, letters=(1, 2), arrows=False)
    wrong(at(1) + [1.15, 0.8], at(3) + [0.25, 0], 0.3)                          # from the empty paper
    m = step("ammonia-and-oxonium")
    d, at = state(c, m, 2, *at_[4], bond=0.62, arrows=False)
    pair = lone(d, m, 2, 6, at(2))
    wrong(pair + [-0.05, 0.08], np.asarray(at(2)) + [0.17, 0.2], 0.5)           # to an atom with four bonds
    m = step("hydrogen-chloride-and-water")
    d, at = state(c, m, 1, *at_[5], bond=0.75, arrows=False)
    wrong(at(1) + [0.18, 0.02], at(4) + [0.0, 0.2], 0.3)                        # from a hydrogen atom to a hydrogen atom
