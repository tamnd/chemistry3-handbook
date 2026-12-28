"""T3, Chapter 5, fig:cbr-dies-slowly. The share that still works after each batch, at 1 and at 5 percent of loss."""

from _t3 import GONE, ROUND, page, says
from _t3_05 import Paper, beside, dot, half

from chb.figlib import figure


@figure("t3-05-it-dies-slowly", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="Two falling curves over 200 batches. At a loss of 1 percent for each batch one half is reached after 69 batches and 13 percent are left after 200. At 5 percent one half is reached after 13.5 batches, and after 100 nearly nothing works.")
def dies(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (1.5, 12.7), (1.5, 6.7), (0, 200), (0, 100))
    p.left(range(0, 101, 25), "still at work, in percent", grid=True)
    p.bottom(range(0, 201, 25), "batches", grid=True)
    for d, col, w in ((0.01, ROUND, 2.0), (0.05, GONE, 2.0)):
        c.path([p.at(n, 100 * (1 - d) ** n) for n in range(0, 201, 2)], color=col, width=w)
        q = p.at(half(d), 50)
        dot(c, q, "dot" if d < 0.02 else "square", col, 0.11)
        beside(c, (q[0], q[1] + 0.15), f"{half(d):.3g} batches", "right", 0.25, color=col)
    beside(c, p.at(110, 37), "1 percent for each batch", "right", 0.15, color=ROUND)
    beside(c, p.at(38, 16), "5 percent for each batch", "right", 0.15, color=GONE)
    says(c, 13.2, 7.3, "computed from our losses")
