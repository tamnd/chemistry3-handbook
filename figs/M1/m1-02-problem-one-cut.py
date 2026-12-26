"""M1, Chapter 2, fig:gnt-problem-cut. Ten chains, and one of them cut in the middle."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, SOFT, WRONG, bold, figure, frame, page, say
from _m1_03 import thread


@figure("m1-02-problem-one-cut", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Two panels. Left: ten equal chains as threads, one below the other. Right: the same ten, and the fourth is cut into two halves with a gap between them.")
def cut(c):
    page(c, FULL, 2.1)
    for x, words in ((0.1, "before: ten chains"), (6.85, "after: nine chains and two halves")):
        frame(c, x, 0.15, x + 6.5, 5.15, SOFT)
        say(c, x + 0.3, 4.75, bold(words), pos="right")
        for k in range(10):
            y = 4.2 - 0.41 * k
            if k == 3 and x > 1:
                thread(c, x + 0.4, y, 2.65, SMALL, 1.9)
                thread(c, x + 3.45, y, 2.65, SMALL, 1.9)
                c.segment((x + 3.15, y - 0.2), (x + 3.35, y + 0.2), color=WRONG, width=1.8)
            else:
                thread(c, x + 0.4, y, 5.7, CHAIN, 1.5)
    assert GREY
