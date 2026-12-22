"""F4, Chapter 5, fig:ske-problem-which. Five molecules with ten carbons and one oxygen, to test against C10H16O."""

from _f4_skel import MARK, page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
S = molecules.structure
FIVE = (S("structures/camphor.yaml"), S("structures/menthol.yaml"), S("structures/geranial.yaml"), S("structures/carvone.yaml"),
        S("structures/geraniol.yaml"))
assert [m.formula for m in FIVE] == ["C10H16O", "C10H20O", "C10H16O", "C10H14O", "C10H18O"]


@figure("f4-05-problem-which-formula", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Five skeletons with the letters A to E, each with ten carbons and one oxygen. A has a ring with a bridge across it, a double line to "
            "O and three branches. B is a ring of six with an OH and two branches. C is a chain with two double lines, two branches and a double "
            "line to O at the end. D is a ring of six with a double line, a double line to O, and a branch with a double line. E is a chain like C "
            "with OH at the end.")
def problem_which_formula(c):
    page(c, FULL, 2.9)
    for mol, x, y, sign in zip(FIVE, (1.9, 5.5, 10.4, 2.9, 9.4), (5.6, 5.6, 5.6, 1.95, 1.95), "ABCDE", strict=True):
        skeleton(c, mol, (x, y), bond=0.72)
        c.text((x, y - 1.6), rf"\strut \textbf{{{sign}}}", color=MARK)
