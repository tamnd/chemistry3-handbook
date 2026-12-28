"""M2, Chapter 8, fig:mse-levels. The levels of foreign atoms close to the edges of the gap. The small steps are drawn too large."""

from _m2_08 import ELECTRON, FULL, HOLE, axis, dot, figure, page, rungs, say

STEP = 0.045                                                           # eV, boron in silicon (wikipediadoping2026)
assert 1.7 < STEP / 0.02585 < 1.8


@figure("m2-08-levels-in-the-gap", size=(FULL, 2.9), kind="graph",
        alt="Three pairs of bands, the lower one full and the upper one empty. The first pair has nothing in the gap. In the second, dashes with blue discs lie close under the upper "
            "band, and arrows lead up. In the third, dashes with empty rings lie close above the lower band, and arrows lead up to them from the full band.")
def three(c):
    page(c, FULL, 2.9)
    axis(c, 0.6, 1.2, 6.5)
    for x, words in ((2.4, "pure"), (6.2, "with phosphorus"), (10.0, "with boron")):
        rungs(c, x, 2.3, 1.2, 2.7, 1, n=8)
        rungs(c, x, 2.3, 4.9, 6.4, 0, n=8)
        say(c, x, 0.6, words)
    for d in (-0.75, 0, 0.75):
        c.segment((6.2 + d - 0.2, 4.4), (6.2 + d + 0.2, 4.4), color="ink", width=1.4)
        dot(c, 6.2 + d, 4.4, ELECTRON, r=0.12)
        c.path([(6.2 + d, 4.55), (6.2 + d, 4.97)], color=ELECTRON, width=1.1, arrow="->")
        c.segment((10.0 + d - 0.2, 3.25), (10.0 + d + 0.2, 3.25), color="ink", width=1.4)
        dot(c, 10.0 + d, 3.25, HOLE, r=0.12)
        c.path([(10.0 + d, 2.63), (10.0 + d, 3.08)], color=ELECTRON, width=1.1, arrow="->")
    c.path([(2.4, 2.8), (2.4, 4.8)], color="ink", width=0.9, arrow="<->")
    say(c, 2.55, 3.8, "1.12 eV", pos="right")
    say(c, 7.5, 4.4, "donors", pos="right")
    say(c, 11.3, 3.25, "acceptors", pos="right")
    say(c, 11.3, 2.8, "0.045 eV", pos="right", color="mutedtext")
