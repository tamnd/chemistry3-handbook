"""A2, Chapter 2, fig:mas-summary. The way from a peak to a formula, with what is struck out at each step."""

from _a2_02 import FULL, GREY, MASS, OUT, RIGHT, STRUT, figure, page
from _a2_ideas import box, link

STEPS = ((["the last group", "of peaks"], ("the tallest bar", "as an answer")), (["is it whole?", "gaps, odd or even"], ("pieces of", "the molecule")),
         (["four decimals", "and a net"], ("all outside", "the net")), (["whole $D$? the", "peak one higher?"], ("halves, and", "too many C")))


@figure("a2-02-summary-from-peak-to-formula", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Four boxes in a row joined by arrows: the last group of peaks; is it whole, with gaps and odd or even; four decimals and a "
            "net; is D whole and what does the peak one unit higher say. From each box an arrow goes down to a grey struck out note. "
            "The last arrow leads to a box: one formula, or a short list for the next witness.")
def summary(c):
    page(c, FULL, 3.0)
    last = None
    for k, (words, gone) in enumerate(STEPS):
        x = 1.6 + 3.42 * k
        b = box(c, x, 6.4, 2.92, 1.35, words, colour=MASS)
        if last:
            link(c, last, b)
        for j, w in enumerate(gone):
            c.text((x, 4.05 - 0.45 * j), STRUT + w, color=OUT)
            c.segment((x - 1.1, 4.05 - 0.45 * j), (x + 1.1, 4.05 - 0.45 * j), color=OUT, width=1.0)
        c.arrow((x, 5.65), (x, 4.45), color=GREY, width=0.9)
        last = b
    c.path([(13.34, 6.4), (13.38, 6.4), (13.38, 1.2), (10.4, 1.2)], color="ink", width=0.9, arrow="->")
    box(c, 6.8, 1.2, 7.0, 1.35, ["one formula, or a short list", "with a question for the next witness"], colour=RIGHT, strong=True)
