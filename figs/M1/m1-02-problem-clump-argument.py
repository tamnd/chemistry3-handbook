"""M1, Chapter 2, fig:gnt-problem-letter. Four arguments from an invented letter."""

from _m1_02 import FULL, SMALL, bold, figure, frame, page, say

LINES = ["Soap gives thick solutions as well, and nobody calls it a giant.", "Your large numbers come from dirt.", "The box of the X-rays holds only a few units.", "Nobody has ever made such a molecule step by step."]


@figure("m1-02-problem-clump-argument", size=(FULL, 1.7), aspect="auto", kind="story",
        alt="A sheet of paper with four numbered sentences: soap gives thick solutions as well; your large numbers come from dirt; the box of the X-rays holds only a few units; nobody has ever made such a molecule step by step.")
def letter(c):
    page(c, FULL, 1.7)
    frame(c, 1.0, 0.15, 12.45, 4.15, SMALL, "#FDFAF3", 1.0)
    for k, words in enumerate(LINES):
        say(c, 1.4, 3.55 - 0.93 * k, bold(str(k + 1)), pos="right", color=SMALL, size="small")
        say(c, 2.0, 3.55 - 0.93 * k, words, pos="right", size="small")
