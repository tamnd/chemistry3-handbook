"""F4, Chapter 4, fig:cpx-problem-same. Six drawings of an ion with four A and two B."""

from _f4_complex import page
from _f4_six import six

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-problem-same-or-other", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Six octahedra with a metal M, four A and two B. 1: B above and below. 2: B at the two places in front. 3: B in front on "
            "the left and behind on the right. 4: B above and behind on the left. 5: B in front on the right and behind on the "
            "left. 6: B below and behind on the right.")
def problem_same_or_other(c):
    page(c, FULL, 3.0)
    six(c)
