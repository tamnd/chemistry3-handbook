"""O2, Chapter 8, fig:mic-answer-ring. The ring of the problem, taken apart in two cuts."""

from _o2_08 import FULL, backward, chain, cutline, figure, five, page, ringback, say

H = 2.3


@figure("o2-08-answer-ring-backwards", size=(FULL, H), aspect="auto", kind="structure",
        alt="From left to right. A ring of six with C=O, CH3 and CO-CH3 and a dashed line through its C=C. An open double arrow. An open chain with the numbers 1 to 5 from C=O to C=O and a dashed line between 3 and 4. An open double arrow. Pentane-2,4-dione in orange above but-3-en-2-one in blue.")
def answer(c):
    page(c, FULL, H)
    at = ringback(c, 1.75, 3.2, 0.72)
    cutline(c, at, 2, 3, 0.5)
    backward(c, (3.55, 3.2), 0.65)
    at = five(c, "dione", 6.65, 3.25, 0.7, thick=False)
    cutline(c, at, 3, 4, 0.45)
    backward(c, (9.05, 3.2), 0.65)
    chain(c, "C C(=O) C C(=O) C", 11.65, 4.55, 0.66, "giver")
    say(c, 11.65, 3.15, "+")
    chain(c, "C = C C(=O) C", 11.65, 1.95, 0.7, "taker")
    for x, words in ((1.75, "first the C=C"), (6.65, "then the middle"), (11.65, "two partners")):
        say(c, x, 0.4, words, "mutedtext")
