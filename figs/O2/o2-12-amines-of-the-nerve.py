"""O2, Chapter 12, fig:amn-nerve. Histamine, glutamate and acetylcholine as they are at the pH of the body."""

from _o2_12 import FLESH, PROTON, mark, mole, page, words

from chb.figlib import FULL, figure

H = 1.75
ROW = (("histaminium", 2.0, "histamine", 1), ("glutamate-l-two-carboxylates", 6.5, "glutamate", 5), ("acetylcholine", 11.3, "acetylcholine", 7))


@figure("o2-12-amines-of-the-nerve", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletal formulas. Histamine: a ring of imidazole, two carbon atoms and NH3 with a plus. Glutamate: a chain with two carboxylate groups that each have a minus, and NH3 with a plus. "
            "Acetylcholine: an ester with a chain to a nitrogen atom that has three methyl groups and a plus. The nitrogen atoms with a plus have a disc in colour.")
def nerve(c):
    page(c, FULL, H)
    for name, x, say, n in ROW:
        d = mole(c, name, x, 2.55, 0.62, color="ink")
        mark(c, d, n, PROTON, 0.33)
        words(c, x, 0.4, say, FLESH)
