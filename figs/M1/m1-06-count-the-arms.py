"""M1, Chapter 6, fig:gel-count-the-arms. Six molecules with marks at their arms."""

from _m1_06 import TWO, arm, marked, page, panel, words

from chb.figlib import FULL, figure


@figure("m1-06-count-the-arms", size=(FULL, 3.3), kind="structure",
        alt="Six skeletal formulas with dots at the places that react. Ethane-1,2-diol with an acid: two. Glycerol with an acid: three. Citric acid with an alcohol: three, one at each acid group. Methanol with an acid: one. Ethane-1,2-diamine with an epoxide: four, two at each nitrogen atom. Styrene, when its double bond opens: two.")
def count_the_arms(c):
    page(c, FULL, 3.3)
    oh = lambda a: a.symbol == "O" and a.h
    cells = [("ethane-1-2-diol", oh, 1, None, "ethane-1,2-diol", "with an acid: 2 arms"), ("glycerol", oh, 1, None, "glycerol", "with an acid: 3 arms"), ("citric-acid", oh, 1, (0, 8, 12), "citric acid", "with an alcohol: 3 arms"),
             ("methanol", oh, 1, None, "methanol", "with an acid: 1 arm"), ("ethane-1-2-diamine", lambda a: a.symbol == "N", 2, None, "ethane-1,2-diamine", "with an epoxide: 4 arms"), ("styrene", lambda a: True, 1, (0, 1), "styrene", "double bond opens: 2 arms")]
    for k, (name, test, n, only, says, how) in enumerate(cells):
        x, y = 2.3 + 4.45 * (k % 3), 6.95 - 4.15 * (k // 3)
        panel(c, x - 2.15, y - 2.65, x + 2.15, y + 1.35)
        marked(c, name, x, y - (0.07 if k == 2 else 0.15), test, n, only=only, bond=0.45 if k == 2 else 0.62)
        words(c, x, y - 1.75, says)
        words(c, x, y - 2.25, how, TWO)
