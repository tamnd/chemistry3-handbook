"""A1, Chapter 8, fig:rdx-two-curves. Two computed curves without names, for a problem."""

from _a1_08 import page, two_curves

from chb.figlib import FULL, figure


@figure("a1-08-problem-two-curves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two curves of the potential against the volume from 0 to 80 millilitres. Curve 1 begins near 0.65 volts, has a high jump at 20 millilitres and ends near "
            "1.7 volts. Curve 2 begins near 0.25 volts, has a small steep piece at 35 millilitres and ends near 0.77 volts.")
def problem(c):
    page(c, FULL, 2.6)
    two_curves(c)
