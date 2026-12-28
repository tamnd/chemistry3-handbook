"""B3, Chapter 13, fig:sqc-error. Above the wrong idea: a tape through a reader. Below: a heap of snips, laid in rows, and the text."""

import math
import random

from _b3 import RIGHT, WRONG, cross
from _b3_01 import panel, words
from _b3_12 import page
from _b3_strand import FILL
from chb.figlib import FULL, figure


def tape(c, x, y, letters, size=0.26, turn=0.0):
    a = math.radians(turn)
    for k, b in enumerate(letters):
        u = [(k * size, -0.15), ((k + 1) * size, -0.15), ((k + 1) * size, 0.15), (k * size, 0.15)]
        c.polygon([(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in u], fill=FILL[b], color="#475569", width=0.4)


@figure("b3-13-error-from-first-to-last", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Above, in a red box with a cross, a long tape of coloured squares runs through a machine, and a finished text comes out of it. Below, in a green box, there is a heap of short snips in all directions, then the same snips in rows under each other, and then one row that is the text, with one empty place in it.")
def first_to_last(c):
    page(c, FULL, 3.0)
    rng = random.Random(6)
    text = "".join(rng.choice("ACGT") for _ in range(44))
    panel(c, 0.1, 5.2, 13.5, 7.65, WRONG, 0.97)
    tape(c, 1.0, 6.1, text)
    c.rounded_rect(5.9, 5.6, 7.6, 6.65, 0.12, fill="#374151", color=None)
    words(c, 6.75, 6.1, "reader", colour="white")
    c.arrow((9.0, 6.55), (10.2, 6.55), color="ink", width=1.4)
    words(c, 0.4, 7.25, "from the first letter to the last", "right", WRONG)
    cross(c, 13.0, 7.2, 0.2)
    panel(c, 0.1, 0.1, 13.5, 4.9, RIGHT, 0.97)
    words(c, 0.4, 4.5, "snips from chance places", "right", RIGHT)
    for _ in range(26):
        a, n = rng.randrange(38), rng.randrange(4, 8)
        tape(c, rng.uniform(0.7, 2.7), rng.uniform(1.0, 3.6), text[a:a + n], 0.2, rng.uniform(-35, 35))
    c.arrow((4.7, 2.3), (5.5, 2.3), color="ink", width=1.6)
    x, s, gap = 5.9, 0.164, range(29, 32)
    met = set()
    for r, starts in enumerate(((0, 11, 20, 33), (4, 15, 22, 37), (8, 18, 32))):
        for a in starts:
            n = min(7, 44 - a)
            tape(c, x + a * s, 3.6 - 0.45 * r, text[a:a + n], s)
            met |= set(range(a, a + n))
    if set(range(44)) - met != set(gap):
        raise ValueError("the gap is not where it is drawn")
    words(c, x, 4.5, "laid in rows", "right", RIGHT)
    c.arrow((9.5, 2.3), (9.5, 1.75), color="ink", width=1.6)
    tape(c, x, 1.35, text[:29], s)
    tape(c, x + 32 * s, 1.35, text[32:], s)
    c.polygon([(x + 29 * s, 1.2), (x + 32 * s, 1.2), (x + 32 * s, 1.5), (x + 29 * s, 1.5)], fill="white", color=WRONG, width=1.2)
    words(c, x, 0.65, "a text, and what is still missing", "right")
