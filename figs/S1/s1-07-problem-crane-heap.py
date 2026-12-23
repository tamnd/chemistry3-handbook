"""S1, Chapter 7, fig:stk-problem-crane-heap. Problem: eight things in a heap, which go up?"""

from _s1 import Art, box, page
from _s1_07 import piece

from chb.figlib import FULL, figure

COLOURS = "real"
EIGHT = (("steel chair", (1.75, 3.3), 1.1, 0), ("book", (4.95, 3.5), 1.05, 6), ("steel", (8.2, 3.3), 1.05, 0), ("tyre", (11.6, 3.2), 1.05, 0),
         ("pillow", (1.75, 0.6), 1.05, 0), ("aluminium", (4.85, 0.45), 1.05, 0), ("bucket", (8.1, 0.45), 1.05, 0), ("pan", (11.05, 0.6), 1.0, 0))


@figure("s1-07-problem-crane-heap", size=(FULL, 2.5), kind="drawing",
        alt="Eight things. Above: a grey metal chair, a book, a can with a square sign, a tyre. Below: a pillow, a can with a round sign, a grey metal bucket, a pan.")
def problem_crane_heap(c):
    page(c, FULL, 2.5)
    Art(c).shape(box(0.05, 0.05, 13.41, 6.3, 0.3), "#EFE6D6", "#C9B99C", 1.0)
    for name, p, s, turn in EIGHT:
        piece(c, name, p, s, turn)
