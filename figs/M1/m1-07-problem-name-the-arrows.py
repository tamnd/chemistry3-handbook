"""M1, Chapter 7: problem name the arrows."""

from _m1_07 import page, three

from chb.figlib import FULL, figure


H = 3.6


@figure("m1-07-problem-name-the-arrows", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three steps, 1 to 3. In 1, the bond between two groups R breaks with one full arrow to one of them, and two radicals come out. In 2, a "
            "radical adds to styrene, and in the product the dot stands on a CH2 group. In 3, two chain ends join, and the product "
            "has a dot.")
def problem(c):
    page(c, FULL, H)
    three(c, wrong=True)
