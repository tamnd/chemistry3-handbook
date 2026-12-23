"""A2, Chapter 8, fig:cpl-check-tree. Two pieces of squared paper with the first line of a tree."""

from _a2_08 import FULL, GREY, STRUT, figure, page, span

SQ = 0.5


@figure("a2-08-check-tree", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two pieces of squared paper, 1 and 2. In the middle of the upper edge of each stands one short line, the beginning of a tree. One square is 2 Hz wide.")
def empty(c):
    page(c, FULL, 2.5)
    for k in range(2):
        x0, n, m = 0.3 + 6.85 * k, 12, 9
        for i in range(n + 1):
            c.segment((x0 + i * SQ, 0.7), (x0 + i * SQ, 0.7 + m * SQ), color=GREY, width=0.35)
        for i in range(m + 1):
            c.segment((x0, 0.7 + i * SQ), (x0 + n * SQ, 0.7 + i * SQ), color=GREY, width=0.35)
        c.segment((x0 + 6 * SQ, 0.7 + m * SQ + 0.4), (x0 + 6 * SQ, 0.7 + m * SQ - 0.5), color="ink", width=2.4)
        c.text((x0 + 0.15, 5.75), STRUT + f"Question {k + 1}", pos="right", gap=0)
        span(c, x0 + 6 * SQ, x0 + 7 * SQ, 0.52, "2 Hz", up=False, gap=1)
