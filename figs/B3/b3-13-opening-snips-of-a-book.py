"""B3, Chapter 13, fig:sqc-opening. On the left a page of 27 rows with the gene of insulin, on the right snips of it in a heap, with a fixed seed."""

import math
import random

from _b3 import EDGE
from _b3_01 import words
from _b3_12 import page
from _b3_numbers import gene
from _b3_strand import FILL
from chb.figlib import FULL, figure

ROW, SIZE = 26, 0.2


def snip(c, x, y, letters, turn, smudge):
    t = math.radians(turn)

    def at(u, v):
        return x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)
    half = len(letters) * SIZE / 2
    c.polygon([at(-half - 0.06, -0.17), at(half + 0.06, -0.17), at(half + 0.06, 0.17), at(-half - 0.06, 0.17)], fill="white", color=EDGE, width=0.7)
    for k, a in enumerate(letters):
        u = -half + k * SIZE
        c.polygon([at(u, -0.1), at(u + SIZE, -0.1), at(u + SIZE, 0.1), at(u, 0.1)], fill="#9CA3AF" if k == smudge else FILL[a], color=None)


@figure("b3-13-opening-snips-of-a-book", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="On the left a page with 27 full rows of small coloured squares, one for each letter. An arrow goes to the right. There lies a heap of about ninety short snips with the same coloured squares, turned in all directions and one over the other. Some squares are grey smudges.")
def opening(c):
    page(c, FULL, 3.0)
    text = gene()
    c.polygon([(0.15, 0.2), (5.75, 0.2), (5.75, 7.35), (0.15, 7.35)], fill="white", color=EDGE, width=1.0)
    for r in range(27):
        for k in range(ROW):
            a = text[r * ROW + k]
            x, y = 0.35 + k * SIZE, 6.95 - 0.25 * r
            c.polygon([(x, y), (x + SIZE, y), (x + SIZE, y + 0.17), (x, y + 0.17)], fill=FILL[a], color=None)
    c.arrow((5.95, 3.8), (6.95, 3.8), color="ink", width=1.6)
    rng = random.Random(13)
    for _ in range(90):
        u, v = rng.gauss(0, 1), rng.gauss(0, 1)
        r = math.hypot(u, v)
        s = min(1, 1.55 / r)
        n = rng.randrange(6, 11)
        at = rng.randrange(0, 27 * ROW - n)
        snip(c, 10.3 + 1.45 * u * s, 3.9 + 1.55 * v * s, text[at:at + n], rng.uniform(-90, 90), rng.randrange(40))
    words(c, 10.3, 0.35, "no page number, no order", colour="mutedtext")
