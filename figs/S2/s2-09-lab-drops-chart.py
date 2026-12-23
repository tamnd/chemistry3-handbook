"""S2, Chapter 9, fig:drp-lab-drops-chart. The empty chart of the lab: three rows of twenty boxes, one box for each drop."""

from _s2 import CM, WORD, Art, box, page
from _s2_09 import boxes

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-lab-drops-chart", size=(FULL, 1.45), kind="drawing",
        alt="An empty chart with three rows. The rows have the numbers 1, 2 and 3. Each row has twenty boxes, and small numbers over them mark the boxes 5, 10, 15 and 20.")
def lab_drops_chart(c):
    page(c, FULL, 1.45)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, CM * 1.45 - 0.05, 0.25), "#FFFFFF", "#C9B99C", 1.2)
    for k in range(3):
        y = 2.05 - 0.85 * k
        a.word((0.6, y + 0.3), rf"\textbf{{{k + 1}}}", "Large")
        boxes(a, 1.1, y, 20)
    for n in (5, 10, 15, 20):
        a.word((1.1 + 0.6 * (n - 0.5), 3.05), str(n), WORD)
