"""T2, Chapter 11, fig:scd-birth-and-growth. The same 60 particles of solid as 3 crystals of 20 and as 15 crystals of 4."""

from _t2 import BACK, GREY, SUGAR, WATER, page, words
from _t2_01 import rect
from chb.figlib import FULL, figure


@figure("t2-11-birth-and-growth", size=(FULL, 2.7), kind="particles",
        alt="Two boxes of a clear liquid with 60 small squares each. On the left they form three large crystals. On the right they "
            "form fifteen small ones.")
def views(c):
    page(c, FULL, 2.7)
    for x0, name in ((0.5, "3 crystals of 20 particles"), (7.1, "15 crystals of 4 particles")):
        rect(c, x0, 0.4, x0 + 5.85, 5.6, colour=GREY, fill=WATER, k=0.93, width=0.9, layer=BACK)
        words(c, x0 + 2.92, 6.1, name)
    s = 0.3


    def block(x, y, wide, high):
        for i in range(wide):
            for j in range(high):
                rect(c, x + s * i, y + s * j, x + s * (i + 1), y + s * (j + 1), colour=SUGAR, fill=SUGAR, k=0.6, width=0.7)


    large = [(1.0, 3.5), (3.9, 2.6), (1.7, 0.95)]
    for x, y in large:
        block(x, y, 5, 4)
    small = [(7.4 + 1.13 * i + 0.24 * (j % 2), 0.95 + 1.62 * j + 0.27 * (i % 2)) for i in range(5) for j in range(3)]
    for x, y in small:
        block(x, y, 2, 2)
    assert 20 * len(large) == 4 * len(small) == 60
