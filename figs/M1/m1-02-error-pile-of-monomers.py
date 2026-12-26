"""M1, Chapter 2, fig:gnt-error-pile. Balls that touch and balls that are joined, each with a hand that pulls at one."""

from _m1_02 import CHAIN, FULL, GREY, RIGHT, SMALL, SOFT, WRONG, bold, cross, figure, frame, hook, math, page, say, tied, tint


@figure("m1-02-error-pile-of-monomers", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Left, struck out: a pile of balls that touch, and an arrow takes one ball away without the others. Right, with a hook: a chain of balls lies on the ground, and an arrow pulls at its end so that the next ones are lifted along with it.")
def pile(c):
    page(c, FULL, 2.3)
    for x, ink, words in ((0.1, WRONG, "a pile: one ball comes, the rest stays"), (6.85, RIGHT, "a polymer: the others come along")):
        frame(c, x, 0.15, x + 6.5, 5.65, SOFT)
        (cross if ink == WRONG else hook)(c, x + 0.4, 5.2, 0.17, ink, 2.2)
        say(c, x + 0.75, 5.2, bold(words), pos="right", color=ink)
        c.segment((x + 0.3, 0.6), (x + 6.2, 0.6), color=GREY, width=1.2)
    r = 0.28
    for row in range(4):
        for k in range(6 - row):
            c.circle((1.1 + 2 * r * k + r * row, 0.6 + r + 1.732 * r * row), r, n=28, color=SMALL, fill=tint(SMALL, 0.75), width=1.1)
    x, y = 1.1 + r * 4 + 2 * r * 1, 0.6 + r + 1.732 * r * 4
    c.circle((x + 1.2, y + 0.95), r, n=28, color=SMALL, fill=tint(SMALL, 0.75), width=1.1)
    c.arrow((x + 1.6, y + 1.1), (x + 2.6, y + 1.5), color=GREY, width=1.6)
    lying = [(7.4 + 0.5 * k, 0.6 + r + (0.12 if k % 2 else 0)) for k in range(6)]
    rising = [(10.35 + 0.42 * k, 0.6 + r + 0.09 * k ** 2 + 0.12) for k in range(1, 6)]
    tied(c, lying + rising, 0.24, light=0.65, width=2.2)
    a, b = rising[-1]
    c.arrow((a + 0.3, b + 0.35), (a + 0.62, b + 1.25), color=GREY, width=1.6)
    assert math
