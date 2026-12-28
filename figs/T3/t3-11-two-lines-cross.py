"""T3, Chapter 11, fig:fpr-two-lines. A china cup against paper cups."""

from _t3 import MASS, page, says, words
from _t3_11 import CUP, PAPER, PAPER_CUP, graph, tie

from chb.figlib import figure

W = 0.020


@figure("t3-11-two-lines-cross", size=(5.3, 3.2), kind="graph", aspect="auto",
        alt="Two straight lines against the number of uses from 0 to 60. Paper cups: from zero to 1.8 kilograms. The china cup: from 0.30 to 1.5 kilograms, a flatter line. They cross after 30 uses at 0.90 kilograms.")
def fig(c):
    page(c, 5.3, 3.2)
    f = graph(c, (1.6, 1.85, 12.6, 6.9), (0, 60), (0, 2.0), range(0, 61, 10), [0, 0.5, 1.0, 1.5, 2.0], "uses", "kg CO$_2$e since the start")
    f.curve(((0, 60), (0, 60 * PAPER_CUP)), color=PAPER, width=1.8, dash="dashed")
    f.curve(((0, 60), (CUP, CUP + 60 * W)), color=MASS, width=1.8)
    n = tie(CUP, PAPER_CUP, W)
    f.point(n, n * PAPER_CUP, r=3.2)
    p = f(n, 0)
    c.segment(tuple(p), tuple(f(n, n * PAPER_CUP)), color="mutedtext", width=0.8, dash="dotted")
    words(c, *f(n + 0.8, 0.72), "the tie, after 30 uses", pos="right")
    words(c, *f(49, 1.68), "paper cups", pos="left", colour=PAPER)
    words(c, *f(52, 1.18), "one china cup", pos="right", colour=MASS)
    words(c, *f(1, 0.66), "its making", pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "our round numbers")
