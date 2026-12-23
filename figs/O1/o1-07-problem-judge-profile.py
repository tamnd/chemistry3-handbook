"""O1, Chapter 7, fig:hil-problem-judge. The three drawings that a reader judges."""

from _o1_07_judge import judge

from chb.figlib import FULL, figure


@figure("o1-07-problem-judge-profile", size=(FULL, 2.4), kind="energy-profile",
        alt="Three profiles. a: one pass, with the name of the cation on its top. b: two passes with the cation in the valley "
            "between them, the first pass higher. c: the same with the second pass higher.")
def three(c):
    judge(c, False)
