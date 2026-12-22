"""F2, Chapter 5, fig:mak-over-the-ring. Water passed the ring: taking some out mends the level and not the concentration."""

import random

from _f2_05 import DEEP, GOOD, PUSH, SALT, WATER, dropper

from chb.figlib import FULL, figure

R, OVER = 1.0, 0.8


def neck(c, level, dots):
    """The neck round its ring at 0. dots is the number of grains of salt per unit of height."""
    c.path([(-R, -2.2), (R, -2.2), (R, level), (-R, level)], closed=True, color=None, fill=DEEP)
    c.segment((-R, level), (R, level), color=WATER, width=0.8)
    for s in (-1, 1):
        c.segment((s * R, -2.2), (s * R, 2.6), width=1.0)
    c.segment((-1.35 * R, 0), (1.35 * R, 0), width=1.2)
    rng, n, i = random.Random(5), round(dots * (level + 2.2)), 0
    while i < n:                                                  # one in each strip, so that every part has the same number
        c.circle((rng.uniform(-0.85, 0.85), -2.2 + (level + 2.2) * (i + 0.5) / n), 0.07, fill=SALT, color="ink", width=0.3)
        i += 1


@figure("f2-05-over-the-ring", size=(FULL, 2.7), panels=3, kind="apparatus",
        alt="Three pictures of the neck of a flask with dots for the salt. In the first the water stands above the ring and the dots are thin. In the second a dropper has taken "
            "some out: the level is at the ring and the dots are as thin as before. The third is how it should be: the level is at the ring and the dots are closer.")
def over(a, b, d):
    for c in (a, b, d):
        c.view(-2.7, 2.7, -3.2, 4.4)
    neck(a, OVER, 7)
    neck(b, 0, 7)
    dropper(b, (0.3, 0.9), length=3.4, fill=DEEP)
    neck(d, 0, 11)
    for c, name, note, colour in ((a, "too much water", "too low", PUSH), (b, "some taken out", "still too low", PUSH), (d, "as it should be", "right", GOOD)):
        c.caption = name
        c.text((0, -2.35), note, pos="below", color=colour)
