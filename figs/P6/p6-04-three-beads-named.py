"""P6, Chapter 4, fig:mon-beads-named. The six ways with the boxes 2, 5 and 9."""

from itertools import permutations

from _p6_04 import FULL, GREY, SMALL, named, page, rect, words

from chb.figlib import figure


@figure("p6-04-three-beads-named", size=(FULL, 2.6), kind="drawing",
        alt="Six rows of ten boxes. In each row the boxes 2, 5 and 9 hold one bead each, with the numbers 1, 2 and 3 in "
            "another order each time: 123, 132, 213, 231, 312, 321.")
def f(c):
    page(c, FULL, 2.6)
    a, x0 = 0.86, 2.4
    for i in range(10):
        words(c, x0 + a * (i + 0.5), 6.3, str(i + 1), size=SMALL, color=GREY)
    words(c, 2.2, 6.3, "box", size=SMALL, color=GREY, pos="left")
    for k, order in enumerate(permutations("123")):
        y = 5.25 - 0.98 * k
        words(c, 1.9, y + 0.38, f"way {k + 1}", pos="left", size=SMALL)
        for i in range(10):
            rect(c, x0 + a * i, y, x0 + a * (i + 1), y + 0.76)
        for i, s in zip((1, 4, 8), order):
            named(c, x0 + a * (i + 0.5), y + 0.38, s, r=0.25)
