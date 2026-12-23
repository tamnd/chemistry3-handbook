"""O1, Chapter 7, fig:hil-answer-judge. The three drawings with the places of the mistakes."""

from _o1_07_judge import judge

from chb.figlib import FULL, figure


@figure("o1-07-answer-judge-profile", size=(FULL, 2.4), kind="energy-profile",
        alt="The three profiles with marks. a is wrong: the cation has no valley. b is right. c is wrong: a ring marks the second "
            "pass, which is higher than the first.")
def three(c):
    judge(c, True)
