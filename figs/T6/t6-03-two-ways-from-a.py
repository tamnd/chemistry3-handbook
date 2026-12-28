"""T6, Chapter 3, fig:sel-two-ways-from-a. Two reactions side by side from the same A: one molecule changes by itself, or two of them meet."""

from _t6 import A, B, RIGHT, WRONG, mol, page, says, words
from _t6_03 import COAL, coal

from chb.figlib import FULL, figure


@figure("t6-03-two-ways-from-a", size=(FULL, 2.3), kind="drawing",
        alt="On the left a violet molecule of A. An upper arrow leads to a molecule of B with a ring, with the words: one changes "
            "by itself, rate k1 c. A lower arrow starts from two molecules of A that touch and leads to two dark squares of C, with "
            "the words: two must meet, rate k2 c squared.")
def views(c):
    page(c, FULL, 2.3)
    mol(c, 3.0, 4.3, "A", r=0.24)
    c.arrow((3.6, 4.3), (8.0, 4.3), width=2.0, color=RIGHT)
    mol(c, 8.6, 4.3, "B", r=0.24)
    words(c, 5.8, 4.75, "one changes by itself")
    words(c, 5.8, 3.88, r"$r_\mathrm{B} = k_1c$")
    words(c, 9.1, 4.3, "B, wanted", pos="right", colour=B)
    mol(c, 2.75, 1.7, "A", r=0.24)
    mol(c, 3.25, 1.7, "A", r=0.24)
    c.arrow((3.75, 1.7), (8.0, 1.7), width=2.0, color=WRONG)
    coal(c, 8.55, 1.7, r=0.24)
    coal(c, 9.05, 1.7, r=0.24)
    words(c, 5.8, 2.15, "two must meet")
    words(c, 5.8, 1.28, r"$r_\mathrm{C} = k_2c^2$")
    words(c, 9.5, 1.7, "C, not wanted", pos="right", colour=COAL)
    words(c, 0.3, 3.0, ["the same", "A"], pos="right", colour=A)
    c.path([(1.75, 3.3), (2.6, 4.1)], arrow="->", width=1.0, color=A)
    c.path([(1.75, 2.7), (2.4, 1.95)], arrow="->", width=1.0, color=A)
    says(c, 13.2, 0.3, "invented reactions")
