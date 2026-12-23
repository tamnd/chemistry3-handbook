"""S14, Chapter 4, fig:shr-pair-between-two-nuclei. Two nuclei, two electrons between them, and the four pulls."""

import numpy as np
from _s14 import MINUS, PLUS, PULL
from _s14_04 import page, words
from chb.figlib import FILL, WIDE, figure, tint

LEFT, RIGHT, MID = np.array([2.9, 1.75]), np.array([7.9, 1.75]), 5.4


def ball(c, p, r, colour, plus):
    c.circle(p, r, color=colour, fill=colour, width=0.5)
    s = 0.55 * r
    c.segment((p[0] - s, p[1]), (p[0] + s, p[1]), color="white", width=1.4)
    if plus:
        c.segment((p[0], p[1] - s), (p[0], p[1] + s), color="white", width=1.4)


@figure("s14-04-pair-between-two-nuclei", size=(WIDE, 1.45), kind="drawing",
        alt="Two red nuclei with a plus, left and right. Between them two blue electrons with a minus. From each electron an arrow goes "
            "to the left nucleus and an arrow goes to the right nucleus.")
def between(c):
    page(c, WIDE, 1.45)
    t = np.linspace(0, 2 * np.pi, 90)
    c.polygon([(MID + 4.3 * np.cos(a), 1.75 + 1.3 * np.sin(a)) for a in t], color=None, fill=tint(MINUS, 0.92), layer=FILL)
    for y in (2.2, 1.3):
        for p in (LEFT, RIGHT):
            e = np.array([MID, y])
            v = (p - e) / np.hypot(*(p - e))
            c.arrow(e + 0.28 * v, p - 0.42 * v, color=PULL, width=1.5)
        ball(c, (MID, y), 0.17, MINUS, False)
    for p, t in ((LEFT, "nucleus"), (RIGHT, "nucleus")):
        ball(c, p, 0.24, PLUS, True)
        words(c, (p[0], 1.1), t, size="footnotesize")
    words(c, (MID, 2.72), "the shared pair", size="footnotesize")
