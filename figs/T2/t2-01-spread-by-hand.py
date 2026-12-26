"""T2, Chapter 1, fig:stw-spread-by-hand. Ten boxes with the rule "a quarter to each neighbour", after 0, 3, 12 and 48 steps.
On screen the interactive stw-spread-by-hand."""

from _t2 import MOLECULES, SUGAR, words
from _t2_01 import MARK, boxes, graph, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-spread-by-hand", size=(FULL, 3.0), kind="graph",
        alt="Four small graphs with ten bars each. At the start five bars are full and five are empty. After 3 steps the edge has "
            "steps, after 12 steps it is a slope over all boxes, after 48 steps the bars are nearly level.")
def views(c):
    page(c, FULL, 3.0)
    for i, n in enumerate((0, 3, 12, 48)):
        x = 1.25 + 3.1 * i
        row = boxes(n)
        g = graph(c, (x, 1.75, x + 2.7, 5.7), (0, 10), (0, 70), [], [0, 32, 64] if i == 0 else [], "", "")
        for k, v in enumerate(row):
            a, b = g(k + 0.06, 0), g(k + 0.94, v)
            if v > 0.3:
                rect(c, a[0], a[1], b[0], b[1], colour=MOLECULES, fill=MOLECULES, k=0.5, width=0.5)
        c.segment(g(0, 32), g(10, 32), color=SUGAR, width=0.9, dash="dashed", layer=MARK)
        words(c, x + 1.35, 6.35, "at the start" if n == 0 else f"after {n} steps")
        words(c, x + 1.35, 1.35, f"{row[0]:.0f} … {row[-1]:.0f}".replace("…", "to"), colour=MOLECULES)
    words(c, 0.9, 0.75, "first box to last box, in numbers", pos="right", colour=MOLECULES)
    words(c, 13.1, 0.75, "dashed: 32, the end of all walks", pos="left", colour=SUGAR)
    words(c, 0.9, 7.05, "how much is in each box", pos="right")
