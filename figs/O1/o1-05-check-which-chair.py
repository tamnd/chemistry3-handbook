"""O1, Chapter 5, fig:trn-check-chair. Four chairs with one group each. Which are the common chairs of their molecules?"""

from _o1_05r import draw_chair, page, words

from chb.figlib import FULL, figure

H = 1.75
FOUR = ((0, 0, "down", "CH3"), (0, 2, "up", "OH"), (0, 1, "up", "C2H5"), (0, 3, "down", "C(CH3)3"))


@figure("o1-05-check-which-chair", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four chairs. A has a methyl group that points outward, B an OH group that is upright, C an ethyl group that points outward, and D a "
            "tert-butyl group that is upright.")
def which_chair(c):
    page(c, FULL, H)
    for k, (high, corner, way, name) in enumerate(FOUR):
        x = (1.6, 5.0, 8.2, 12.1)[k]
        draw_chair(c, (x, 2.7), {corner: {way: name}}, 1.0, high)
        words(c, x, 0.45, rf"\textbf{{{'ABCD'[k]}}}")
