"""T3, Chapter 11, fig:fpr-when. The still picture of the moving figure: making 0.40 kg, wash 0.010 kg."""

from _t3 import MASS, page, says, words
from _t3_11 import PAPER, PAPER_CUP, graph, tie

from chb.figlib import figure

MAKE, W = 0.40, 0.010
assert round(tie(MAKE, PAPER_CUP, W)) == 20


@figure("t3-11-fpr-when-they-tie", size=(5.3, 3.2), kind="graph", aspect="auto",
        alt="Two straight lines against the number of uses from 0 to 100. Paper cups climb from zero to 3 kilograms. The lasting cup starts at 0.40 kilograms and climbs to 1.4. They cross after 20 uses at 0.60 kilograms.")
def fig(c):
    page(c, 5.3, 3.2)
    f = graph(c, (1.6, 1.85, 12.6, 6.9), (0, 100), (0, 3.6), range(0, 101, 20), [0, 1, 2, 3], "uses", "kg CO$_2$e since the start")
    f.curve(((0, 100), (0, 100 * PAPER_CUP)), color=PAPER, width=1.8, dash="dashed")
    f.curve(((0, 100), (MAKE, MAKE + 100 * W)), color=MASS, width=1.8)
    n = tie(MAKE, PAPER_CUP, W)
    f.point(n, n * PAPER_CUP, r=3.2)
    words(c, *f(n + 1.5, 0.33), f"they tie after {n:.0f} uses", pos="right")
    words(c, *f(70, 2.55), "paper cups", pos="left", colour=PAPER)
    words(c, *f(72, 0.85), "the lasting cup", pos="right", colour=MASS)
    words(c, *f(3, 3.3), "making 0.40 kg, one wash 0.010 kg", pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "our round numbers")
