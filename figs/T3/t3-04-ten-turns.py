"""T3, Chapter 4, fig:svt-ten-turns. One kilogram at a return of 90 percent, turn after turn."""

from _t3 import GONE, ROUND, page, says, words
from _t3_04 import Paper, bar

from chb.figlib import figure


@figure("t3-04-ten-turns", size=(5.3, 2.9), kind="graph", aspect="auto",
     alt="Eleven bars, from the start to turn 10. Each bar is nine tenths as high as the one before, and the lost tenth stands on it as a dashed, brown piece. The first bar is 1 kg, the bar after ten turns 0.35 kg.")
def ten(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (1.2, 12.9), (1.45, 6.2), (-0.6, 10.6), (0, 1))
    p.left((0, 0.5, 1), "still in the loop, in kg", names=("0", "0.5", "1"), grid=True)
    p.bottom(range(11), "turns", names=["start"] + [str(k) for k in range(1, 11)])
    w = 0.72
    for k in range(11):
        left, was = 0.9 ** k, 0.9 ** max(k - 1, 0)
        x, y0 = p.at(k, 0)
        y1, y2 = p.at(k, left)[1], p.at(k, was)[1]
        bar(c, x - w / 2, y0, w, y1 - y0, ROUND)
        bar(c, x - w / 2, y1, w, y2 - y1, GONE, hatch=True, gap=0.12)
        if k in (1, 5, 10):
            words(c, x, y1 - 0.25, f"{left:.2f}", size="small")
    says(c, 13.2, 6.9, "computed for a return of 90 percent")
