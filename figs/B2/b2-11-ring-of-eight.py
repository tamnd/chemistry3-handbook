"""B2, Chapter 11, fig:mtc-ring-of-eight. The ring of 2XND from outside, as a thread."""

import math

from _b2_11 import LABEL, TURN, page, say, tint
from _b2_11_space import RING, places, smooth
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-ring-of-eight", size=(FULL, H), kind="molecule-3d",
        alt="Eight equal proteins stand in a closed ring, each one a hairpin of two spirals, seen from above along the axis. Halfway out on each "
            "lies a dark red spot, the acid group. All eight spots stand on one circle. In the middle of the ring is a wide open space. A bar has "
            "the length of 10 angstrom.")
def draw(c):
    page(c, FULL, H)
    threads = places("motor-2xnd")
    s, X, Y = 0.128, 4.6, 3.8
    put = lambda q: (X + s * q[0], Y - s * q[2])
    things = []
    for k, name in enumerate(RING):
        _, numbers, points = threads[name]
        line = smooth(points)
        ink = TURN if k % 2 else "#4D7C0F"
        for i in range(0, len(line) - 1, 3):
            piece = line[i:i + 4]
            h = float(piece[:, 1].mean())
            things.append((h, [put(p) for p in piece], tint(ink, min(0.8, max(0.0, 0.42 - h / 75)))))
        things.append((60, put(points[numbers.index(58)]), None))
    for _, p, col in sorted(things, key=lambda t: t[0]):
        if col:
            c.path(p, color=col, width=2.6)
        else:
            c.circle(p, 0.17, fill=LABEL, color="white", width=0.7)
    c.circle((X, Y), 16.5 * s, n=80, color=LABEL, width=0.9, dash="dashed")
    c.circle((X, Y), 0.05, fill="ink", color="ink")
    c.segment((X, Y), (X + 16.5 * s * math.cos(0.35), Y + 16.5 * s * math.sin(0.35)), width=0.9)
    say(c, 9.0, 6.2, "eight equal proteins", "right", TURN)
    say(c, 9.0, 5.75, "each one is a hairpin", "right")
    say(c, 9.0, 4.4, "the acid group", "right", LABEL)
    say(c, 9.0, 3.95, "16 to 17 Å from the axis", "right")
    say(c, 9.0, 2.6, "seen from outside:", "right", "mutedtext")
    say(c, 9.0, 2.15, "pale lies deeper", "right", "mutedtext")
    c.segment((9.0, 0.75), (9.0 + 10 * s, 0.75), width=1.5)
    say(c, 9.0 + 10 * s + 0.2, 0.75, "10 Å", "right")
