"""M1, Chapter 2, fig:gnt-membrane. A vessel with a wall that lets the solvent through and holds the chains back, and a tube on each side."""

from _m1_02 import CHAIN, FULL, GREY, INK, LIQUID, bold, figure, page, rect, say, snake


@figure("m1-02-count-with-a-membrane", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="A closed vessel with a dashed wall in the middle. Left is pure solvent, right a solution with four chains. A narrow tube stands on each half. The liquid stands higher in the right tube, and the difference is marked h.")
def membrane(c):
    page(c, FULL, 2.75)
    x0, x1, y0, y1, mid = 1.6, 9.0, 0.35, 3.1, 5.3
    a, b, low, high, top = 3.3, 7.3, 3.9, 5.7, 6.65
    rect(c, x0, y0, x1, y1, None, LIQUID, 0)
    for x, level in ((a, low), (b, high)):
        rect(c, x - 0.2, y1 - 0.02, x + 0.2, level, None, "#A9CFE6", 0)
    c.path([(a - 0.2, top), (a - 0.2, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (b + 0.2, y1), (b + 0.2, top)], color=GREY, width=1.5)
    c.path([(a + 0.2, top), (a + 0.2, y1), (b - 0.2, y1), (b - 0.2, top)], color=GREY, width=1.5)
    c.segment((mid, y0), (mid, y1), color=INK, width=2.2, dash="dashed")
    for x, y, n, across in ((5.7, 2.6, 14, 7), (7.7, 2.35, 9, 4), (5.85, 1.35, 9, 5), (7.35, 1.15, 14, 6)):
        snake(c, x, y, n, across, 0.2, 0.3, 0.07)
    c.arrow((4.6, 1.75), (5.6, 1.75), color=INK, width=1.3)
    c.segment((a + 0.3, low), (9.6, low), color=GREY, width=0.8, dash="dashed")
    c.segment((b + 0.3, high), (9.6, high), color=GREY, width=0.8, dash="dashed")
    c.arrow((9.45, low + 0.05), (9.45, high - 0.03), color=CHAIN, width=1.4)
    say(c, 9.7, (low + high) / 2, "$h$", pos="right", color=CHAIN, size="small")
    say(c, 9.7, 2.6, ["The solvent goes", "through the wall,", "the chains do not."], pos="right")
    say(c, 3.0, 1.2, "solvent", color=GREY)
    say(c, 10.35, (low + high) / 2, "holds the push", pos="right", color=GREY)
    say(c, 9.7, 0.85, bold("a solution of chains"), pos="right", color=CHAIN)
    c.segment((9.62, 0.85), (8.75, 0.85), color=CHAIN, width=0.8)
