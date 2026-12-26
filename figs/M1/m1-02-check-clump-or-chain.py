"""M1, Chapter 2, fig:gnt-check-clump. Four results for the check."""

from _m1_02 import FULL, SOFT, bold, figure, frame, page, say

CARDS = [["In another solvent", "the particles are ten", "times smaller."], ["The solution is", "thick."], ["All double bonds", "are gone. The", "particles are as", "large as before."], ["The substance makes", "no crystals."]]


@figure("m1-02-check-clump-or-chain", size=(FULL, 1.35), aspect="auto", kind="story",
        alt="Four cards. 1: in another solvent the particles are ten times smaller. 2: the solution is thick. 3: all double bonds are gone and the particles are as large as before. 4: the substance makes no crystals.")
def check(c):
    page(c, FULL, 1.35)
    for k, words in enumerate(CARDS):
        x = 0.1 + 3.34 * k
        frame(c, x, 0.15, x + 3.22, 3.25, SOFT, "white", 1.0)
        say(c, x + 0.25, 2.85, bold(str(k + 1)), pos="right", size="small")
        say(c, x + 1.61, 1.95, words)
