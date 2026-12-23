"""S13, Chapter 11, fig:fam-where-you-meet-them. A balloon, a sign, a seam of metal and a flash."""

import math

from _s13 import page

from chb.figlib import FULL, figure, tint


@figure("s13-11-where-you-meet-them", size=(FULL, 2.5), kind="drawing",
        alt="Four small drawings. A balloon with helium on a string. A sign made of a bent glass tube with neon that glows red. Two plates of metal and a hot spot between them with a cloud of "
            "argon over it. A camera flash with xenon and rays of light.")
def meet(c):
    page(c, FULL, 2.5)
    for k in range(1, 4):
        c.segment((3.4 * k, 0.9), (3.4 * k, 6.0), color="light", width=0.8)
    # helium
    c.circle((1.7, 4.4), 1.0, color="ink", width=1.0, fill=tint("#DC2626", 0.75))
    c.path([(1.55, 3.2), (1.85, 3.2), (1.7, 3.42)], closed=True, color="ink", width=0.8, fill=tint("#DC2626", 0.5))
    c.path([(1.7, 3.2), (1.6, 2.7), (1.82, 2.2), (1.7, 1.7)], color="ink", width=0.8)
    # neon
    s = [(4.1 + 2.0 * t / 40, 3.9 + 0.95 * math.sin(3 * math.pi * t / 40)) for t in range(41)]
    c.rounded_rect(3.75, 2.4, 6.45, 5.4, 0.12, color="ink", width=1.0, fill="#1F2937")
    c.path(s, color=tint("#F97316", 0.55), width=7.0)
    c.path(s, color="#F97316", width=3.0)
    # argon
    for x0, x1 in ((7.05, 8.42), (8.58, 9.95)):
        c.path([(x0, 2.2), (x1, 2.2), (x1, 2.7), (x0, 2.7)], closed=True, color="ink", width=0.9, fill=tint("#6B7280", 0.6))
    c.path([(7.5, 2.75), (8.0, 3.75), (9.0, 3.75), (9.5, 2.75)], closed=True, color=None, fill="#A5F3FC")
    c.path([(8.2, 5.5), (8.8, 5.5), (8.95, 3.85), (8.05, 3.85)], closed=True, color="ink", width=1.0, fill="white")
    c.segment((8.5, 5.5), (8.5, 3.2), color="ink", width=1.4)
    c.circle((8.5, 2.85), 0.2, color="#F97316", fill="#FDE68A", width=1.0)
    c.text((9.2, 3.35), "argon", pos="right", gap=0, size="footnotesize")
    # xenon
    c.rounded_rect(10.9, 2.3, 13.0, 3.8, 0.12, color="ink", width=1.0, fill=tint("#6B7280", 0.75))
    c.circle((11.95, 3.0), 0.5, color="ink", width=1.0, fill="white")
    c.path([(11.35, 3.95), (12.55, 3.95), (12.55, 4.5), (11.35, 4.5)], closed=True, color="ink", width=1.0, fill="#FEF9C3")
    for a in (50, 70, 90, 110, 130):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((11.95 + 0.9 * u, 4.0 + 0.9 * v), (11.95 + 1.6 * u, 4.0 + 1.6 * v), color="#CA8A04", width=1.4)
    for x, a, b in ((1.7, "helium", "in a balloon"), (5.1, "neon", "in a red sign"), (8.5, "argon", "around a hot seam"), (11.95, "xenon", "in a flash of light")):
        c.text((x, 1.05), a, pos="center")
        c.text((x, 0.55), b, pos="center", size="footnotesize", color="mutedtext")
