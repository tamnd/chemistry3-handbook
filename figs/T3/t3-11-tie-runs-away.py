"""T3, Chapter 11, fig:fpr-runs. The break-even number against the wash, for a cup of 0.30 kg and paper cups of 0.030 kg."""

from _t3 import MASS, page, says, words
from _t3_11 import CUP, PAPER, PAPER_CUP, graph, tie

from chb.figlib import figure


@figure("t3-11-tie-runs-away", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="A curve of the break-even number against the wash from 0 to 0.030 kilograms. It starts at 10 uses, passes 30 at 0.020, 150 at 0.028 and 300 at 0.029, and climbs beside an upright dashed line at 0.030 kilograms, the paper cup.")
def fig(c):
    page(c, 5.3, 3.0)
    f = graph(c, (1.6, 1.85, 11.6, 6.4), (0, 32), (0, 330), [0, 5, 10, 15, 20, 25, 30], [0, 100, 200, 300], "one wash, g CO$_2$e", "uses until the tie")
    f.curve(([0.1 * i for i in range(291)], [tie(CUP, PAPER_CUP, i / 10000) for i in range(291)]), color=MASS, width=1.9)
    c.segment(tuple(f(30, 0)), tuple(f(30, 330)), color=PAPER, width=1.3, dash="dashed")
    words(c, *f(30.4, 250), ["one", "paper cup"], pos="right", colour=PAPER)
    for w, dx, dy in ((0, 0.5, 26), (20, -0.4, 26), (28, -0.6, 6), (29, -0.6, 0)):
        n = tie(CUP, PAPER_CUP, w / 1000)
        f.point(w, n, r=2.8)
        words(c, *f(w + dx, n + dy), f"{n:.0f}", pos="right" if w == 0 else "left")
    says(c, 13.2, 0.3, "computed with our round numbers")
