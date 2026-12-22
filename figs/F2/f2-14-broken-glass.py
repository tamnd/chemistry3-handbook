"""F2, Chapter 14, fig:emg-glass. Brush and pan, a box with hard walls, and a soft bag with a piece of glass through it."""

import math

from _f2_14 import BAD, GOOD, STEEL, WATER, WOOD, shards, tint, words

from chb.figlib import FULL, figure


@figure("f2-14-broken-glass", size=(FULL, 2.1), kind="drawing",
        alt="Three pictures. Left: pieces of glass on the floor are swept with a brush into a pan. Middle: a box with hard walls and a lid, with the word glass on it, and the pan above it. Right, crossed out: a soft bag, and a piece of glass has come through its side towards a hand that carries it.")
def glass(c):
    c.view(0, 13.4, 0, 5.31)
    f = 0.95
    for x0, x1, colour in ((0.1, 4.75, GOOD), (5.0, 8.75, GOOD), (9.0, 13.3, BAD)):
        c.rounded_rect(x0, 0.7, x1, 5.15, 0.14, fill=tint(colour, 0.94), color=colour, width=1.0)
        c.segment((x0 + 0.1, f), (x1 - 0.1, f), width=0.8)
    # brush and pan
    shards(c, 2.45, f + 0.02, 0.8)
    c.path([(0.55, f + 0.55), (0.75, f + 0.03), (1.75, f + 0.03)], color=STEEL, width=3.4)
    c.path([(0.62, f + 0.4), (0.25, f + 0.75)], color=STEEL, width=4.2)
    shards(c, 1.15, f + 0.09, 0.42)
    a = math.radians(38)
    foot = (3.3, f + 0.1)
    c.path([(foot[0] + 0.55 * math.cos(a), foot[1] + 0.55 * math.sin(a)), (4.45, 3.2)], color=WOOD, width=4.2)
    c.polygon([(3.05, f + 0.02), (3.75, f + 0.02), (3.98, f + 0.5), (3.42, f + 0.72)], fill=tint(WOOD, 0.4), color=WOOD, width=0.9)
    for i in range(6):
        c.segment((3.1 + 0.12 * i, f + 0.03), (3.46 + 0.09 * i, f + 0.62), color=WOOD, width=0.7)
    c.path([(3.0, f + 1.05), (1.8, f + 1.05)], color=GOOD, width=1.8, arrow="->")
    words(c, 2.35, 4.7, "brush and pan, no hand", color=GOOD)
    # the box with hard walls
    c.polygon([(6.05, f), (7.75, f), (7.75, f + 1.9), (6.05, f + 1.9)], fill="white", color="ink", width=2.4)
    c.polygon([(5.92, f + 1.9), (7.88, f + 1.9), (7.88, f + 2.15), (5.92, f + 2.15)], fill=STEEL, color="ink", width=1.0)
    c.rounded_rect(6.3, f + 0.55, 7.5, f + 1.25, 0.05, fill=tint(WATER, 0.8), color=WATER, width=0.9)
    words(c, 6.9, f + 0.9, "glass")
    words(c, 6.9, 4.7, "a box, hard walls", color=GOOD)
    # the soft bag
    x = 11.0
    c.path([(x - 0.9, f), (x + 0.85, f), (x + 1.02, f + 0.8), (x + 0.75, f + 1.6), (x + 0.2, f + 2.1), (x + 0.4, f + 2.5), (x - 0.4, f + 2.5), (x - 0.2, f + 2.1), (x - 0.8, f + 1.6), (x - 1.05, f + 0.8)],
           closed=True, fill=tint("ink", 0.6), color="ink", width=1.0)
    c.segment((x - 0.24, f + 2.1), (x + 0.24, f + 2.1), width=2.0)
    c.polygon([(x + 0.7, f + 0.95), (x + 1.75, f + 0.72), (x + 0.85, f + 0.55)], fill=tint(WATER, 0.6), color=BAD, width=1.2)
    c.path([(x + 1.2, f + 2.1), (x + 1.45, f + 1.05)], color=BAD, width=1.5, arrow="->")
    words(c, x + 1.15, f + 2.75, "the next hand", color=BAD, size="scriptsize")
    words(c, 11.15, 4.7, "a soft bag: no", color=BAD)
    words(c, 6.7, 0.32, "The person who carries the bag out was not there when the glass broke.", size="scriptsize", color="mutedtext")
