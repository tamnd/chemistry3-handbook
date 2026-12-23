"""A1, Chapter 8, fig:rdx-two-curves-answer. The two curves of the problem with the places where one reads."""

from _a1_08 import page, two_curves

from chb.figlib import FULL, figure


@figure("a1-08-answer-two-curves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The two curves with marks. Curve 1: the end at 20 millilitres, 0.77 volts at 10, 1.70 volts at 40. Curve 2: the end at 35 millilitres, 0.36 volts at "
            "17.5, 0.77 volts at 70. The letters Q, S, P and Q stand at the four marks beside the curves.")
def answer(c):
    page(c, FULL, 2.6)
    two_curves(c, marks=True)
