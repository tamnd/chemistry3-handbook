"""S14, Chapter 3, fig:brg-river-walk. Bragg by the river in 1912, with the spots of a crystal in his head."""

import math

from _s14_03 import FILL, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def willow(c, x, y, s=1.0):
    c.path([(x - 0.13 * s, y), (x + 0.13 * s, y), (x + 0.07 * s, y + 1.9 * s), (x - 0.07 * s, y + 1.9 * s)], closed=True, color=None, fill="#8B6B4A", layer=FILL)
    c.circle((x, y + 2.2 * s), 0.75 * s, color=None, fill=tint("#5E8C4A", 0.45), layer=FILL)
    for i in range(-5, 6):
        u = x + 0.19 * s * i
        top = y + 2.2 * s + 0.62 * s * math.sqrt(max(0.0, 1 - (i / 5.6) ** 2))
        c.path([(u, top), (u + 0.07 * s * i, top - 0.7 * s), (u + 0.08 * s * i, y + (0.75 + 0.05 * (i % 3)) * s)], color="#4B7A3A", width=0.9)


@figure("s14-03-river-walk", size=(FULL, 2.7), kind="story",
        alt="A young man walks on a path beside a river with a willow and a stone bridge. A cloud of thought over him holds a dark plate with a regular pattern of white spots.")
def river_walk(c):
    page(c, FULL, 2.7)
    c.path([(0, 0), (13.46, 0), (13.46, 1.55), (0, 1.55)], closed=True, color=None, fill=tint("#5E8C4A", 0.72), layer=FILL)
    c.path([(0, 1.55), (13.46, 1.55), (13.46, 2.65), (0, 2.65)], closed=True, color=None, fill=tint("#3B82B6", 0.62), layer=FILL)
    c.path([(0, 2.65), (13.46, 2.65), (13.46, 3.0), (0, 3.0)], closed=True, color=None, fill=tint("#5E8C4A", 0.55), layer=FILL)
    c.path([(0, 0.35), (13.46, 0.35), (13.46, 0.8), (0, 0.8)], closed=True, color=None, fill="#E8DCC3", layer=FILL)
    for x, y in ((0.6, 2.25), (3.2, 1.9), (5.4, 2.35), (12.55, 2.4), (6.6, 1.85)):
        c.path([(x + 0.09 * i, y + 0.04 * math.sin(1.3 * i)) for i in range(9)], color="white", width=1.0)
    stone = "#C9BFAE"
    left, right = 7.7, 12.4
    arch = [(left + 0.8 + 1.55 + 1.5 * math.cos(math.pi * (1 - i / 30)), 1.95 + 1.05 * math.sin(math.pi * i / 30)) for i in range(31)]
    c.path([(left, 1.95), (left, 3.25), (right, 3.25), (right, 1.95), *arch[::-1]], closed=True, color="#8A7F6E", width=0.9, fill=stone, layer=FILL)
    c.path([(left - 0.1, 3.25), (right + 0.1, 3.25), (right + 0.1, 3.45), (left - 0.1, 3.45)], closed=True, color="#8A7F6E", width=0.9, fill=stone)
    for i in range(12):
        u = left + 0.25 + 0.38 * i
        c.segment((u, 3.45), (u, 3.75), color="#8A7F6E", width=1.4)
    c.segment((left, 3.8), (right, 3.8), color="#8A7F6E", width=2.0)
    willow(c, 1.5, 2.75)
    ph.person(c, (5.2, 0.6), h=2.0, arm=-40)
    for (x, y), r in (((5.75, 2.95), 0.07), ((5.95, 3.25), 0.11), ((6.2, 3.65), 0.16)):
        c.circle((x, y), r, color="muted", width=0.8, fill="white")
    cx, cy = 6.3, 5.25
    c.path([(cx + (2.35 + 0.13 * math.cos(9 * t)) * math.cos(t), cy + (1.25 + 0.11 * math.cos(9 * t)) * math.sin(t)) for t in [2 * math.pi * i / 180 for i in range(180)]],
           closed=True, color="muted", width=1.0, fill="white")
    c.path([(cx - 0.95, cy - 0.85), (cx + 0.95, cy - 0.85), (cx + 0.95, cy + 0.85), (cx - 0.95, cy + 0.85)], closed=True, color=None, fill="#2B2F36")
    c.circle((cx, cy), 0.1, color=None, fill="white")
    for r, turn, n, q in ((0.34, 0, 4, 0.05), (0.52, 45, 4, 0.06), (0.66, 26.6, 4, 0.045), (0.66, 63.4, 4, 0.045), (0.74, 0, 4, 0.04)):
        for k in range(n):
            a = math.radians(turn + 360 * k / n)
            c.circle((cx + r * math.cos(a), cy + r * math.sin(a)), q, color=None, fill="white")
    c.text((cx + 1.55, cy), STRUT + "?", size="Large", color="#6D28D9")
    c.text((cx - 1.55, cy), STRUT + "?", size="Large", color="#6D28D9")
