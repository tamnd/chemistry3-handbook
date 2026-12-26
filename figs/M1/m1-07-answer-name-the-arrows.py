"""M1, Chapter 7: answer name the arrows."""

from _m1_07 import page, three

from chb.figlib import FULL, figure


H = 3.6


@figure("m1-07-answer-name-the-arrows", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The three steps repaired. In 1, two half arrows leave the bond, one to each side. In 2, the dot stands at the carbon atom beside the "
            "ring. In 3, the product of two chain ends has no dot.")
def answer(c):
    page(c, FULL, H)
    three(c, wrong=False)
