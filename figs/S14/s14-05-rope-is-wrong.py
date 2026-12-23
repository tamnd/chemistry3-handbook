"""S14, Chapter 5, fig:une-rope-is-wrong. The rope of many school books, and the pulls and pushes that it hides."""

import numpy as np
from _s14 import PULL, PUSH
from _s14_05 import MINUS, PLUS, page, words
from chb.figlib import FILL, FULL, figure, tint


def person(c, x, y, to, k=1.0, colour="#4B5563"):
    """A stick person who pulls on a rope at the height y + 0.72k. to is 1 for a pull to the right, -1 for one to the left."""
    hip, neck = np.array([x + 0.1 * to * k, y + 0.55 * k]), np.array([x + 0.32 * to * k, y + 1.05 * k])
    c.path([(x - 0.3 * to * k, y), hip, (x + 0.02 * to * k, y)], color=colour, width=1.6)
    c.segment(hip, neck, color=colour, width=1.6)
    c.path([neck, (x - 0.18 * to * k, y + 0.72 * k)], color=colour, width=1.4)
    c.circle(neck + (0.1 * to * k, 0.2 * k), 0.17 * k, color=colour, fill=colour, width=0.5)


@figure("s14-05-rope-is-wrong", size=(FULL, 2.75), kind="drawing",
        alt="Above, one person at the left and three persons at the right pull on a rope. The knot in the rope is far to the right. Below, a hydrogen nucleus "
            "with one plus and a chlorine nucleus with 17 plus. The shared pair is between them. Both nuclei pull on it, and the other electrons of chlorine "
            "push it away.")
def rope(c):
    page(c, FULL, 2.75)
    y = 4.75
    c.segment((1.6, y + 0.72), (11.6, y + 0.72), color="#B08968", width=2.2)
    person(c, 1.9, y, -1)
    for x in (8.9, 9.95, 11.0):
        person(c, x, y, 1)
    c.circle((7.4, y + 0.72), 0.13, fill="#BE123C", color=None)
    c.segment((6.5, y + 0.3), (6.5, y + 1.15), color="muted", width=0.8, dash="dashed")
    c.text((0.75, y + 0.72), r"\textbf{H}")
    c.text((12.7, y + 0.72), r"\textbf{Cl}")
    c.segment((0.4, 4.25), (13.0, 4.25), color="light", width=0.8)
    h, cl, e = np.array([2.6, 2.1]), np.array([10.2, 2.1]), np.array([7.0, 2.1])
    c.circle(cl, 1.75, fill=tint(MINUS, 0.88), color=None, layer=FILL)
    c.circle(cl, 1.05, fill=tint(MINUS, 0.74), color=None, layer=FILL)
    for p, r, t in ((h, 0.27, "+"), (cl, 0.42, "17+")):
        c.circle(p, r, fill=PLUS, color=None)
        c.label(p, t, pos="center", color="white", size="footnotesize")
    for s in (-1, 1):
        q = e + (0, 0.19 * s)
        c.circle(q, 0.14, fill=MINUS, color=None)
        c.segment(q - (0.08, 0), q + (0.08, 0), color="white", width=1.2)
    c.arrow(e + (-0.3, 0), e + (-1.9, 0), color=PULL, width=1.8)
    c.arrow(e + (0.3, 0.2), e + (2.6, 0.2), color=PULL, width=1.8)
    c.arrow(e + (-0.3, -0.35), e + (-1.35, -0.35), color=PUSH, width=1.8)
    c.arrow(e + (0, 0.45), e + (0, 1.0), color=PUSH, width=1.4)
    c.arrow(e + (0, -0.45), e + (0, -1.0), color=PUSH, width=1.4)
    words(c, (4.2, 2.62), "the H nucleus pulls", size="footnotesize", colour=PULL)
    words(c, (8.05, 3.62), "the Cl nucleus pulls", size="footnotesize", colour=PULL)
    c.segment((8.05, 3.4), (8.05, 2.42), color="muted", width=0.5)
    words(c, (4.35, 1.25), "other electrons push", size="footnotesize", colour=PUSH)
    words(c, (7.0, 0.55), "the two push each other", size="footnotesize", colour=PUSH)
