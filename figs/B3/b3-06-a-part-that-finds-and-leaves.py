"""B3, Chapter 6, fig:trx-sigma. Sigma in three frames: it holds the two boxes on the closed helix, the helix is open and the first letters are made, and the machine walks on without it."""

from _b3 import page, tint
from _b3_01 import words
from _b3_06 import MACHINE, SIGMA, lane, polymerase
from chb.figlib import FULL, figure


def sigma(c, x, y, s=1.0):
    """Sigma: two round ends for the two boxes and a neck."""
    c.segment((x - 0.8 * s, y), (x + 0.8 * s, y), color=SIGMA, width=5)
    for d in (-0.8, 0.8):
        c.circle((x + d * s, y), 0.33, fill=tint(SIGMA, 0.55), color=SIGMA, width=1.2)


@figure("b3-06-a-part-that-finds-and-leaves", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three frames under one another, each with both strands of DNA. First, the machine with an orange part sits on the closed helix, and the two ends of this part lie on two coloured boxes. Second, the helix is open at the right box, and a short purple message has begun. Third, the machine has walked to the right with a longer message, and the orange part has come off and floats above.")
def finds_and_leaves(c):
    page(c, FULL, 2.9)
    for k, t in enumerate(("find", "open", "walk")):
        y = 6.05 - 2.4 * k
        words(c, 0.1, y, t, "right")
        centre = 5.2 if k < 2 else 9.6
        polymerase(c, centre, y + 0.1, 4.0 if k < 2 else 3.2, 1.85)
        for a, ink in ((3.75, SIGMA), (5.35, MACHINE)):
            c.rounded_rect(a - 0.3, y - 0.3, a + 0.3, y + 0.3, 0.05, fill=tint(ink, 0.6), color=None)
        if k == 0:
            lane(c, 1.4, 13.2, y)
        elif k == 1:
            lane(c, 1.4, 13.2, y, (5.1, 6.9), (6.0, 6.45), wide=0.45, tail=(-0.12, 0.35))
        else:
            lane(c, 1.4, 13.2, y, (8.6, 10.7), (9.0, 10.3), wide=0.45, tail=(-1.4, 1.1))
        if k < 2:
            sigma(c, 4.55, y + 0.62)
        else:
            sigma(c, 4.55, y + 1.05)
    words(c, 3.75, 4.94, "−35", colour=SIGMA)
    words(c, 5.35, 4.94, "−10", colour=MACHINE)
    words(c, 5.9, 2.3, "sigma", "right", SIGMA)
