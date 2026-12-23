"""O1, Chapter 9, fig:eli-check-main. Four bromides to find the main alkene."""

from _o1_09 import OUT, mark, page, put_sk, words

from chb.figlib import FULL, figure


@figure("o1-09-check-main-alkene", size=(FULL, 1.3), kind="structure",
        alt="Four skeletal formulas. A is 2-bromo-2,3-dimethylbutane. B is 1-bromo-1-methylcyclohexane. C is bromocyclohexane. D is 2-bromopentane.")
def check_main(c):
    page(c, FULL, 1.3)
    for x, name, letter in ((0.75, "2-bromo-2-3-dimethylbutane", "A"), (4.2, "1-bromo-1-methylcyclohexane", "B"), (7.4, "bromocyclohexane", "C"), (10.5, "2-bromopentane", "D")):
        words(c, x - 0.4, 2.85, letter, "ink")
        d, at = put_sk(c, name, x, 1.6)
        n = 1 + next(i for i, a in enumerate(d.mol.atoms) if a.symbol == "Br")
        mark(c, at(n), OUT, 0.3)
