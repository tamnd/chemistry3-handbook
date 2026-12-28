"""B3, Chapter 10, fig:swi-loop-of-dna. A repressor with two pairs of hands on two places, and how far the gene is turned down with one, two and three places (Oehler and others 1990: 20 times with the main place only, two to three times less without one extra place, more than 50 times less without both)."""

import math

from _b3 import page
from _b3_01 import lines, words
from _b3_10 import BRAKE, DNA, gene, place, tint
from chb.figlib import FULL, figure


@figure("b3-10-loop-of-dna", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A line of DNA makes a loop, and a protein with two pairs of heads holds both feet of the loop. Beside it a list: main place only, 20 times; one extra place more, 300 to 500 times; all three places, 1000 times or more.")
def loop(c):
    page(c, FULL, 2.9)
    y, x0, x1 = 1.7, 2.6, 5.0
    c.segment((0.2, y), (x0, y), color=DNA, width=2.4)
    c.segment((x1, y), (5.6, y), color=DNA, width=2.4)
    top = [(x0 + (x1 - x0) / 2 + 1.75 * math.sin(a) * (1 if abs(math.sin(a)) else 1), y + 2.45 - 2.45 * math.cos(a)) for a in (math.radians(30 + 300 * k / 60) for k in range(61))]
    c.path([(x1, y), *top, (x0, y)], color=DNA, width=2.4)
    for x, t in ((x0, "extra place"), (x1, "main place")):
        place(c, x, y, 0.9, BRAKE, 0.16)
        for d in (-0.24, 0.24):
            c.circle((x + d, y + 0.3), 0.17, fill=tint(BRAKE, 0.5), color=BRAKE, width=1.0)
            c.segment((x + d, y + 0.45), (x + 0.6 * d + (0.45 if x == x0 else -0.45), y + 0.95), color=BRAKE, width=1.8)
        words(c, x - (0.2 if x == x0 else -0.2), y - 0.55, t)
    for d in (-1, 1):
        for e in (-0.2, 0.2):
            u = 3.8 + d * 0.62 + e
            c.polygon([(u + 0.27 * math.cos(a), y + 1.4 + 0.52 * math.sin(a)) for a in (2 * math.pi * k / 30 for k in range(30))], fill=tint(BRAKE, 0.75), color=BRAKE, width=1.0)
    gene(c, 5.6, y, 1.35, "gene")
    words(c, 3.8, 5.4, "loop of DNA", colour=DNA)
    words(c, 3.8, 0.45, "one whole repressor, two pairs of hands", colour="mutedtext")
    x = 7.7
    words(c, x, 6.2, "places that are whole", "right", "mutedtext")
    words(c, 13.3, 6.2, "turned down", "left", "mutedtext")
    c.segment((x, 5.85), (13.3, 5.85), width=0.9)
    for k, (a, b) in enumerate((("the main one", "20 times"), ("the main one and one more", "300 to 500 times"), ("all three", "1000 times or more"))):
        v = 5.3 - 1.05 * k
        words(c, x, v, a, "right")
        words(c, 13.3, v, b, "left", BRAKE)
        c.segment((x, v - 0.45), (13.3, v - 0.45), color="#D5D9DE", width=0.6)
