"""S2, Chapter 9, fig:drp-problem-graph. Sam's chart with 9, 11 and 10 coloured boxes."""

from _s2 import CM, WORD, Art, box, page
from _s2_09 import boxes

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-problem-graph", size=(FULL, 1.45), kind="drawing",
        alt="A chart with three rows of boxes. In row 1 nine boxes are blue, in row 2 eleven, and in row 3 ten. Small numbers over the boxes mark box 5 and box 10.")
def problem_graph(c):
    page(c, FULL, 1.45)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, CM * 1.45 - 0.05, 0.25), "#FFFFFF", "#C9B99C", 1.2)
    for k, n in enumerate((9, 11, 10)):
        y = 2.05 - 0.85 * k
        a.word((2.6, y + 0.3), rf"\textbf{{{k + 1}}}", "Large")
        boxes(a, 3.1, y, 12, n)
    for n in (5, 10):
        a.word((3.1 + 0.6 * (n - 0.5), 3.05), str(n), WORD)
