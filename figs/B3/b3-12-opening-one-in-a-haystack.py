"""B3, Chapter 12, fig:pcr-opening. One thread among many that look the same. The ways of the threads are drawn by chance with a fixed seed; nothing is to scale."""

import math
import random

from _b3 import GREY, WRONG, tint
from _b3_01 import words
from _b3_12 import page
from chb.figlib import FULL, figure


def thread(rng, x, y, n=46, step=0.2):
    way, a = [(x, y)], rng.uniform(0, 6.28)
    for _ in range(n):
        a += rng.gauss(0, 0.42)
        x, y = x + step * math.cos(a), y + step * math.sin(a)
        if not 0.35 < x < 13.25 or not 0.35 < y < 6.7:
            a += math.pi * 0.7
            x, y = min(13.25, max(0.35, x)), min(6.7, max(0.35, y))
        way.append((x, y))
    return way


@figure("b3-12-opening-one-in-a-haystack", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="A box full of about ninety tangled grey threads. One of them, of the same width and form, is red. A label says that it is the one text, and that all the others are made of the same four letters.")
def opening(c):
    page(c, FULL, 2.8)
    rng = random.Random(17)
    c.rounded_rect(0.1, 0.1, 13.5, 6.95, 0.15, fill="#F4F8FB", color=GREY, width=0.8)
    for k in range(90):
        c.path(thread(rng, rng.uniform(0.5, 13), rng.uniform(0.5, 6.5)), color=tint(GREY, 0.25 + 0.5 * (k % 5) / 4), width=1.0, smooth=True)
    one = [(4.6 + 0.115 * k + 0.2 * math.sin(k / 3.1), 3.2 + 0.75 * math.sin(k / 5.3) + 0.2 * math.cos(k / 3.3)) for k in range(46)]
    c.path(one, color="white", width=4.0, smooth=True)
    c.path(one, color=WRONG, width=2.0, smooth=True)
    c.rounded_rect(8.0, 5.75, 13.2, 6.65, 0.1, fill="white", color=WRONG, width=0.9)
    words(c, 10.6, 6.2, "the one text that you look for", colour=WRONG)
    c.segment((9.2, 5.75), (one[37][0], one[37][1] + 0.1), color=WRONG, width=0.9)
