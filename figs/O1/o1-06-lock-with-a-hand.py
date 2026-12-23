"""O1, Chapter 6, fig:mir-lock. Two hands meet a ball, and two hands meet one right glove."""

from _o1_06 import ONE, OTHER, cross, glove, grey, hook, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def hand(c, x, y, m):
    glove(c, x, y, m, 0.95, fill=tint(ONE if m == 1 else OTHER, 0.6), cuff=None)


@figure("o1-06-lock-with-a-hand", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Four pairs. A left hand and a ball fit, a right hand and a ball fit. A right hand and a right glove fit. A left hand and a right glove do "
            "not fit.")
def lock(c):
    page(c, FULL, 1.85)
    at = [1.7 + 3.35 * k for k in range(4)]
    for k, (x, m) in enumerate(zip(at, (-1, 1, 1, -1), strict=True)):
        c.rounded_rect(x - 1.58, 0.95, x + 1.58, 3.95, 0.1, fill=tint("#64748B", 0.92), color=None, layer=0)
        hand(c, x - 0.8, 1.45, m)
        words(c, x - 0.8, 1.2, "right" if m == 1 else "left", ONE if m == 1 else OTHER)
        if k < 2:
            c.circle((x + 0.82, 2.45), 0.55, n=60, fill="#E9B44C", color="ink", width=1.0)
            c.path([(x + 0.45, 2.85), (x + 0.66, 2.55), (x + 0.7, 2.2), (x + 0.58, 1.96)], color="ink", width=0.7)
            words(c, x + 0.82, 1.2, "ball")
        else:
            glove(c, x + 0.84, 1.45, 1, 0.95)
            words(c, x + 0.74, 1.2, "right glove")
        (hook if k < 3 else cross)(c, x, 0.5, 0.2)
    grey(c, (at[0] + at[1]) / 2, 4.35, "a partner without a hand")
    grey(c, (at[2] + at[3]) / 2, 4.35, "a partner with a hand")
