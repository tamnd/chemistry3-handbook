"""B2, Chapter 14, three views morning."""

import random

from _b2_14 import CARBON, GREY, door, math, page, panel, sugar, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-14-three-views-morning", size=(FULL, H), kind="three-views",
        alt="Three panels. A person sits up in bed beside a window with a low sun. A liver cell cuts single hexagons off a tree of glycogen, and they leave through a door. A tank with a steady level, an arrow in and an equal arrow out.")
def f(c):
    page(c, FULL, H)
    for k, (head, ink) in enumerate((("what you see", GREY), ("what the molecules do", "#9A3412"), ("how we count it", "#15803D"))):
        x = 0.15 + 4.42 * k
        panel(c, x, 0.2, x + 4.3, 6.0, ink)
        words(c, x + 2.15, 6.35, head, ink if ink != GREY else "ink")
    # the room
    c.rounded_rect(2.55, 3.3, 4.2, 5.6, 0.05, fill="#FDE68A", color="#92400E", width=1.6)
    c.circle((3.37, 3.95), 0.36, fill="#F97316", color=None)
    c.segment((3.37, 3.3), (3.37, 5.6), color="#92400E", width=1.2)
    c.segment((2.55, 4.6), (4.2, 4.6), color="#92400E", width=1.2)
    c.rounded_rect(0.45, 1.55, 4.15, 2.15, 0.08, fill="#CBD5E1", color="#64748B", width=1.0)
    for x in (0.6, 3.95):
        c.segment((x, 1.1), (x, 1.55), color="#64748B", width=2.6)
    c.segment((0.45, 1.5), (0.45, 3.0), color="#64748B", width=3.0)
    c.path([(1.15, 2.35), (1.25, 3.1)], color="#0E7490", width=17)
    c.circle((1.3, 3.72), 0.38, fill="#E8B48F", color="#7C4A2D", width=1.0)
    c.path([(0.96, 3.82), (0.98, 4.07), (1.23, 4.19), (1.53, 4.12), (1.66, 3.92)], color="#4B2E1E", width=3.0)
    c.path([(1.35, 3.2), (1.95, 2.95), (2.35, 3.15)], color="#E8B48F", width=5)
    c.path([(1.1, 2.33), (2.0, 2.45), (2.9, 2.35), (4.0, 2.3)], color="#93C5FD", width=12)
    words(c, 2.3, 0.7, "waking up")
    # the tree and its cut ends
    dice = random.Random(3)
    root = (6.3, 1.75)
    ends = []

    def grow(p, a, n):
        for _ in range(3):
            q = (p[0] + 0.33 * math.cos(a), p[1] + 0.33 * math.sin(a))
            c.segment(p, q, color=CARBON, width=0.8)
            sugar(c, *q, 0.15)
            p = q
        if n:
            for s in (-0.42, 0.42):
                grow(p, a + s + dice.uniform(-0.05, 0.05), n - 1)
        else:
            ends.append(p)

    sugar(c, *root, 0.15)
    grow(root, math.radians(98), 2)
    c.segment((7.85, 1.5), (7.85, 2.75), color="#9A3412", width=3.0)
    c.segment((7.85, 3.45), (7.85, 5.7), color="#9A3412", width=3.0)
    door(c, 7.85, 3.1, 0.66)
    for x, y in ((7.35, 3.1), (8.35, 3.1), (8.55, 3.75), (8.45, 2.35)):
        sugar(c, x, y, 0.15)
    words(c, 8.4, 5.4, "blood", "#B91C1C")
    words(c, 7.3, 5.4, "liver", "#9A3412")
    words(c, 6.72, 0.7, "glycogen is cut")
    # the tank
    c.polygon([(9.75, 1.7), (12.55, 1.7), (12.55, 3.7), (9.75, 3.7)], fill=tint("#B91C1C", 0.8), color=None)
    c.path([(9.75, 5.1), (9.75, 1.7), (12.55, 1.7), (12.55, 5.1)], color="ink", width=1.6)
    c.segment((9.75, 3.7), (12.55, 3.7), color="#B91C1C", width=1.4)
    words(c, 11.15, 2.7, "4.5 g")
    c.arrow((10.4, 5.35), (10.4, 3.95), color="#15803D", width=2.6)
    c.arrow((11.9, 3.95), (11.9, 5.35), color="#15803D", width=2.6)
    words(c, 10.4, 5.62, "in")
    words(c, 11.9, 5.62, "out")
    words(c, 11.15, 0.95, "in = out, so the")
    words(c, 11.15, 0.53, "level stands still")
