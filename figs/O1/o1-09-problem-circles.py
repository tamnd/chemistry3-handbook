"""O1, Chapter 9, fig:eli-problem-circles. Four bromides seen along one bond, for a problem."""

from _o1_09 import circle, page, words

from chb.figlib import FULL, figure

FOUR = ((("Br", "Et", "CH3"), ("H", "H", "CH3")), (("Br", "Et", "CH3"), ("H", "CH3", "H")), (("Br", "H", "CH3"), ("H", "CH3", "CH3")), (("Br", "CH3", "H"), ("CH3", "H", "H")))


@figure("o1-09-problem-circles", size=(FULL, 1.6), kind="structure",
        alt="Four Newman circles, A to D, each with Br at the top in front. A: in front C2H5 on the right and CH3 on the left; behind H at the bottom, H on the left, CH3 on the right. B: the same front; behind "
            "H at the bottom, CH3 on the left, H on the right. C: in front H on the right and CH3 on the left; behind H at the bottom and two CH3. D: in front CH3 on the right and H on the left; behind CH3 at "
            "the bottom and two H.")
def problem_circles(c):
    page(c, FULL, 1.6)
    for k, (front, back) in enumerate(FOUR):
        x = 1.75 + 3.35 * k
        circle(c, (x, 1.95), front, back, 180, r=0.5, reach=1.08, gone=None)
        words(c, x - 1.35, 3.6, "ABCD"[k])
