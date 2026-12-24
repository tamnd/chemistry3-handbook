"""O2, Chapter 4, fig:gri-check-live. Four bromides that shall carry magnesium."""

from _o2 import page
from _o2_04 import sk, tag

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-04-check-will-it-live", size=(FULL, H), kind="drawing",
        alt="Four skeletons with bromine at one end. A has an ether oxygen atom with a methyl group near the other end. B has an OH group. C has a ketone near the other end. D has a COOH group.")
def check(c):
    page(c, FULL, H)
    for x, y, name, letter in ((3.4, 3.4, "1-bromo-3-methoxypropane", "A"), (10.0, 3.4, "2-bromoethanol", "B"), (3.4, 1.05, "6-bromohexan-2-one", "C"),
                               (10.0, 1.05, "3-bromopropanoic-acid", "D")):
        sk(c, name, x, y, 0.72)
        tag(c, letter, x - 2.9, y + 0.5)
