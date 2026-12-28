import math

from _p8 import EDGE, GLASS, GREY, METAL, STRUT, WATER, body, page, tint

from chb.figlib import BACK, FULL, MAIN, figure

COLOURS = "real"


@figure("p8-01-where-it-matters", size=(FULL, 2.9), kind="drawing",
        alt="Three pictures. A tall tower with a sieve at the top, round drops of metal that fall, and water at the bottom. The tip of "
            "a glass pipette with a last bit of liquid in it. A drop of ink on paper that creeps along the fibres.")
def matters(c):
    page(c, FULL, 2.9)
    # the tower
    c.path([(1.0, 1.1), (3.4, 1.1), (3.0, 6.6), (1.4, 6.6)], closed=True, color=METAL, width=1.6, fill=tint(GREY, 0.92))
    c.path([(1.25, 1.15), (3.15, 1.15), (3.12, 1.6), (1.28, 1.6)], closed=True, color=EDGE, width=0.8, fill=tint(WATER, 0.6))
    c.path([(1.65, 6.35), (2.75, 6.35), (2.65, 5.9), (1.75, 5.9)], closed=True, color="ink", width=0.9, fill=tint(METAL, 0.2))
    for n in range(4):
        for m in range(3):
            x = 1.9 + 0.3 * m
            if n == 0:
                c.path([(x - 0.05, 5.75), (x, 5.9), (x + 0.05, 5.75), (x, 5.6)], closed=True, color="ink", width=0.4,
                       fill=METAL)
            else:
                c.circle((x, 5.65 - 1.05 * n - 0.12 * m), 0.085, color="ink", width=0.4, fill=METAL, layer=MAIN)
    # the tip of a pipette
    x, r0, r1 = 6.7, 0.75, 0.2
    left = [(x - r0, 6.7), (x - r0, 5.2), (x - r1, 2.4), (x - r1, 1.3)]
    c.path([*left, *[(2 * x - a, b) for a, b in reversed(left)]], closed=True, color=None, fill=tint(GLASS, 0.85), layer=BACK)
    y = 3.1
    w = r1 + (r0 - r1) * (y - 2.4) / 2.8
    sag = [(x + w * math.sin(t), y - 0.18 * math.cos(t)) for t in [-1.55 + 3.1 * n / 20 for n in range(21)]]
    c.path([(x - r1, 2.4), (x - r1, 1.3), (x, 1.22), (x + r1, 1.3), (x + r1, 2.4), *reversed(sag)], closed=True, color=EDGE, width=0.8,
           fill=tint(WATER, 0.55))
    c.path(left, color=GLASS, width=2.0)
    c.path([(2 * x - a, b) for a, b in left], color=GLASS, width=2.0)
    # ink on paper
    c.path([(9.3, 1.3), (13.1, 1.3), (13.1, 2.7), (9.3, 2.7)], closed=True, color=GREY, width=0.6, fill=tint(GREY, 0.93), layer=BACK)
    for n in range(5):
        y = 1.5 + 0.26 * n
        c.path([(9.3 + 0.19 * m, y + 0.05 * math.sin(0.9 * m + 2 * n)) for m in range(21)], color=GREY, width=0.5, layer=BACK)
    ink = "#1E3A5F"
    c.path([(10.45, 2.7), *[(11.2 + 0.75 * math.cos(math.pi - math.pi * t / 20), 2.7 + 0.5 * math.sin(math.pi * t / 20))
                            for t in range(21)], (12.6, 2.6), (12.55, 2.5), (11.8, 2.48), (11.7, 2.3), (12.2, 2.24), (12.1, 2.14),
            (11.3, 2.05), (10.5, 2.2), (10.0, 2.24), (10.05, 2.34), (10.6, 2.42), (9.85, 2.52), (9.9, 2.62)], closed=True, color=ink,
           width=0.8, fill=tint(ink, 0.35))
    c.circle((11.2, 5.2), 0.5, color=ink, width=1.0, fill=tint(ink, 0.35))
    c.arrow((11.2, 4.5), (11.2, 3.5), color=GREY, width=1.0)
    for x, words in ((2.2, "tower for round shot"), (6.7, "tip of a pipette"), (11.2, "ink on paper")):
        c.text((x, 0.5), STRUT + words)
