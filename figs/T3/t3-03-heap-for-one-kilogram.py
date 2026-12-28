"""T3, Chapter 3, fig:cta-heaps. Four heaps at one scale."""

from _t3 import GONE, block, heap, page, ruler, words

from chb.figlib import figure


@figure("t3-03-heap-for-one-kilogram", size=(5.3, 3.1), kind="drawing",
        alt="Four heaps at one scale, each beside one square of product. A square is one kilogram. E of 0.1: a tenth of a square. E of 3: three squares. E of 25: a heap of 25 squares. E of 100: a heap of 100 squares.")
def heaps(c):
    page(c, 5.3, 3.1)
    a, floor = 0.33, 2.0
    for x, e, name in ((1.5, 0.1, "E = 0.1"), (3.9, 3, "E = 3"), (6.8, 25, "E = 25"), (11.0, 100, "E = 100")):
        heap(c, x, floor, e, 1.0, a)
        words(c, x, floor - 0.4, name, colour=GONE)
    for x in (0.7, 2.75, 5.05, 8.15):
        block(c, x, floor, 1.0, 1.0, a, cols=1)
    ruler(c, 0.3, 0.3, "1 kg", a)
    words(c, 13.2, 0.4, "blue-grey: the product, hatched: what is thrown away", pos="left", colour="mutedtext")
