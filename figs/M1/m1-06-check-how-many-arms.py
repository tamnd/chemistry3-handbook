"""M1, Chapter 6, fig:gel-check-how-many-arms. Four molecules and their partners."""

from _m1_06 import marked, page, panel, words

from chb.figlib import FULL, figure


@figure("m1-06-check-how-many-arms", size=(FULL, 1.9), kind="structure",
        alt="Four skeletal formulas. A: benzene-1,4-diol, with an acid. B: propane-1,3-diamine, with an acid. C: the same diamine, with an epoxide. D: acetic acid, with an alcohol.")
def check_how_many_arms(c):
    page(c, FULL, 1.9)
    for k, (name, says) in enumerate([("benzene-1-4-diol", "with an acid"), ("propane-1-3-diamine", "with an acid"), ("propane-1-3-diamine", "with an epoxide"), ("acetic-acid", "with an alcohol")]):
        x = 1.72 + 3.34 * k
        panel(c, x - 1.57, 0.2, x + 1.57, 4.65)
        marked(c, name, x, 2.7, lambda a: False, 0, bond=0.56)
        words(c, x - 1.35, 4.25, "ABCD"[k])
        words(c, x, 0.65, says)
