"""O1, Chapter 9, fig:eli-check-alkenes. Three bromides to count alkenes: 3, 2 and 1."""

from _o1_09 import OUT, mark, page, put_sk, words

from chb.figlib import FULL, figure


@figure("o1-09-check-all-alkenes", size=(FULL, 1.3), kind="structure",
        alt="Three skeletal formulas. A is 2-bromopentane, a chain of five carbon atoms with bromine on the second one. B is 1-bromo-1-methylcyclohexane, a ring of "
            "six with bromine and a methyl group on one atom. C is bromocyclohexane.")
def check_alkenes(c):
    page(c, FULL, 1.3)
    for x, name, letter in ((0.9, "2-bromopentane", "A"), (5.6, "1-bromo-1-methylcyclohexane", "B"), (10.2, "bromocyclohexane", "C")):
        words(c, x - 0.45, 2.85, letter, "ink")
        d, at = put_sk(c, name, x, 1.6)
        n = 1 + next(i for i, a in enumerate(d.mol.atoms) if a.symbol == "Br")
        mark(c, at(n), OUT, 0.3)
