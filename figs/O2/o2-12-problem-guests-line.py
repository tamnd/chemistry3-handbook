"""O2, Chapter 12, fig:amn-problem-guests. The eight guests and their line, with the place of a new guest on the axis."""

from _o2_12 import GUESTS, OUT, guest_line, page, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o2-12-problem-guests-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight points on two axes and a straight line through them: the number of the benzoic acid from 3.3 to 5 to the right, and the number of the partner of the aniline from 0 to 7 upwards. A dashed line "
            "stands at 4.87 with a question mark.")
def problem(c):
    page(c, FULL, H)
    at = guest_line(c)
    a = GUESTS["NH2", "across"]["benzoic acid"]
    c.path([at(a, 0), at(a, 6.9)], color=OUT, width=1.2, dash="dashed")
    words(c, at(a, 0)[0] + 0.55, at(a, 1)[1], f"{a:.2f}", OUT)
    words(c, at(a, 0)[0] + 0.3, at(a, 4)[1], "?", OUT)
