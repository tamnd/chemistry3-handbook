"""B3, Chapter 12, fig:pcr-cycle-three. All double strands after each of three cycles, from the program that follows every strand (_b3_12_count.py). The moving figure is interactive/first-seen-in-cycle-three."""

from _b3 import GREY, tint
from _b3_01 import words
from _b3_12 import LONG_ONE, OLD, SHORT_ONE, page, rungs, way
from _b3_12_count import rounds
from chb.figlib import FULL, figure

INK = {"old": OLD, "long": LONG_ONE, "short": SHORT_ONE}


def pair(c, x, y, w, two):
    top, low = sorted(two, key=lambda s: not s[3])
    a, b = max(top[1], low[1]), min(top[2], low[2])
    rungs(c, x + w * a, x + w * b, y - 0.1, y + 0.1, 0.16)
    way(c, x + w * top[1], x + w * top[2], y + 0.12, INK[top[0]], 0.08)
    way(c, x + w * low[2], x + w * low[1], y - 0.12, INK[low[0]], 0.08, under=True)


@figure("b3-12-first-seen-in-cycle-three", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Four columns of double strands. At the start one, grey. After cycle 1 two, each with a grey and a pale strand. After cycle 2 four, two of them with a short dark strand on a pale one. After cycle 3 eight, and two of these consist of two short dark strands. They have a frame.")
def cycle_three(c):
    page(c, FULL, 3.3)
    w = 2.75
    for n, pairs in enumerate(rounds(3)):
        x = 0.35 + 3.4 * n
        words(c, x + w / 2, 7.95, "at the start" if n == 0 else f"after cycle {n}")
        rank = {("old", "long"): 0, ("long", "short"): 1, ("short", "short"): 2, ("old", "old"): 0}
        pairs = sorted(pairs, key=lambda p: rank[p[0][0], p[1][0]])
        for k, two in enumerate(pairs):
            y = 7.2 - 5.9 * (k + 0.5) / len(pairs)
            if two[0][0] == two[1][0] == "short":
                c.rounded_rect(x + 0.24 * w, y - 0.32, x + 0.76 * w, y + 0.32, 0.1, fill=tint("#F5C451", 0.65), color="#B45309", width=0.9)
            pair(c, x, y, w, two)
        if n:
            c.segment((x - 0.32, 1.2), (x - 0.32, 8.1), color="#E2E5E9", width=0.7)
    for k, (kind, text) in enumerate((("old", "old"), ("long", "long, one set end"), ("short", "short, two set ends"))):
        x = (0.5, 2.6, 6.5)[k]
        way(c, x, x + 0.8, 0.5, INK[kind], 0.1)
        words(c, x + 0.95, 0.5, text, "right")
    c.rounded_rect(10.7, 0.32, 11.3, 0.68, 0.08, fill=tint("#F5C451", 0.65), color="#B45309", width=0.9)
    words(c, 11.4, 0.5, "both ends set", "right")
