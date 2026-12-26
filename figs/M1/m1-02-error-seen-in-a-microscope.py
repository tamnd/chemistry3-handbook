"""M1, Chapter 2, fig:gnt-error-seen. A chain under a microscope, struck out, and three measurements that lead to a drawing."""

from _m1_02 import CHAIN, FULL, GREY, INK, LIQUID, RIGHT, SMALL, WRONG, SOFT, bold, cross, figure, frame, hook, page, rect, say, snake


@figure("m1-02-error-seen-in-a-microscope", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Left, struck out: a microscope and beside it a round view with a chain of beads. Right, with a hook: three boxes, a small pressure, few ends and a thick liquid, and an arrow from them to a drawing of a chain.")
def seen(c):
    page(c, FULL, 2.5)
    frame(c, 0.1, 0.15, 5.6, 6.2, SOFT)
    frame(c, 5.85, 0.15, 13.35, 6.2, SOFT)
    cross(c, 0.5, 5.75, 0.17, WRONG, 2.2)
    hook(c, 6.25, 5.75, 0.2, RIGHT, 2.2)
    say(c, 0.85, 5.75, bold("first seen, then measured"), pos="right", color=WRONG)
    say(c, 6.65, 5.75, bold("first measured, then drawn"), pos="right", color=RIGHT)
    # the microscope
    c.path([(0.6, 0.95), (2.4, 0.95)], color=GREY, width=4.0)
    c.path([(2.0, 1.0), (2.25, 1.8), (2.2, 2.7), (1.75, 3.35)], color=GREY, width=3.4)
    rect(c, 0.75, 1.72, 2.15, 1.86, GREY, GREY, 0.8)
    c.polygon([(1.0, 2.2), (1.35, 2.05), (2.2, 4.15), (1.85, 4.3)], color=GREY, fill="#E8EAEE", width=1.4)
    c.polygon([(1.88, 4.33), (2.17, 4.2), (2.32, 4.55), (2.03, 4.68)], color=GREY, fill=GREY, width=1.0)
    c.circle((4.15, 2.9), 1.15, n=60, color=GREY, fill=LIQUID, width=1.6)
    snake(c, 3.55, 3.5, 20, 5, 0.3, 0.4, 0.1)
    c.segment((0.45, 0.6), (5.25, 4.95), color=WRONG, width=2.2)
    # the way that it went
    for k, words in enumerate((["a push that", "is too small"], ["ends that", "are too few"], ["a liquid that", "is too thick"])):
        y = 4.55 - 1.6 * k
        frame(c, 6.1, y - 0.6, 8.85, y + 0.6, SMALL, "#FBF3EA", 1.0)
        say(c, 7.47, y + 0.21, words)
        c.segment((8.95, y), (9.75, 2.95), color=GREY, width=1.1)
    c.arrow((9.75, 2.95), (10.4, 2.95), color=GREY, width=1.3)
    snake(c, 10.8, 3.75, 25, 7, 0.34, 0.5, 0.11)
    say(c, 11.85, 1.35, "a conclusion", color=CHAIN)
    assert INK
