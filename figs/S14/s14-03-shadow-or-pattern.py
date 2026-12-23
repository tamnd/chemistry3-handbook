"""S14, Chapter 3, fig:brg-shadow-or-pattern. The two ways to use X-rays: a shadow of a hand, and spots from a crystal."""

import math

from _s14_03 import FILL, RAY, STRUT, View, cube, page, tint

from chb.figlib import FULL, figure

HAND = [(-0.42, -0.95), (-0.45, -0.25), (-0.85, 0.05), (-0.98, 0.42), (-0.8, 0.5), (-0.5, 0.2), (-0.42, 0.3), (-0.46, 1.02), (-0.36, 1.12), (-0.26, 1.02),
        (-0.18, 0.42), (-0.12, 0.45), (-0.08, 1.2), (0.02, 1.3), (0.12, 1.2), (0.12, 0.45), (0.18, 0.43), (0.28, 1.08), (0.38, 1.16), (0.47, 1.06),
        (0.4, 0.36), (0.46, 0.3), (0.66, 0.78), (0.76, 0.82), (0.82, 0.72), (0.62, 0.0), (0.42, -0.4), (0.4, -0.95)]
BONES = [[(-0.05, -0.85), (-0.36, 0.05), (-0.36, 0.95)], [(0.0, -0.85), (0.0, 0.1), (0.02, 1.15)], [(0.05, -0.85), (0.3, 0.05), (0.36, 1.0)],
         [(0.1, -0.85), (0.5, 0.05), (0.72, 0.68)], [(-0.1, -0.85), (-0.55, 0.05), (-0.86, 0.38)]]


def slanted(x, y, s, pts, lean=0.42):
    """Points of an upright sheet that is seen from the side."""
    return [(x + s * lean * u, y + s * (v + 0.28 * u)) for u, v in pts]


def plate(c, x, y, s=1.0, high=1.75):
    c.path(slanted(x, y, s, [(-1.35, -high), (1.35, -high), (1.35, high), (-1.35, high)]), closed=True, color="ink", width=0.9, fill="#E9E4D8", layer=FILL)


@figure("s14-03-shadow-or-pattern", size=(FULL, 2.3), kind="drawing",
        alt="On the left, rays go out from a tube to a hand and to a plate behind it. The plate shows the shadow of the hand with darker bones. On the right, one thin beam goes to a small cube of crystal. The plate behind it shows a large spot in the middle and a regular pattern of small spots.")
def shadow_or_pattern(c):
    page(c, FULL, 2.3)
    y = 3.35
    c.segment((6.73, 0.4), (6.73, 5.6), color="light", width=0.9)
    for x0, words in ((0.0, "a shadow"), (6.9, "a pattern")):
        c.rounded_rect(x0 + 0.15, y - 0.35, x0 + 0.95, y + 0.35, 0.1, color="ink", width=0.9, fill="light")
        c.text((x0 + 3.2, 0.35), STRUT + words)
    for v in (-1.35, -0.7, 0.0, 0.7, 1.35):
        c.segment((1.0, y), (5.35, y + v * 1.25), color=RAY, width=0.8)
    c.path(slanted(3.05, y - 0.05, 0.82, HAND), closed=True, color="#A8764F", width=1.0, fill="#E9C9AE")
    plate(c, 5.45, y)
    c.path(slanted(5.45, y - 0.05, 1.15, HAND), closed=True, color=None, fill="#B9B3A6")
    for b in BONES:
        c.path(slanted(5.45, y - 0.05, 1.15, b), color="#3F3B34", width=2.2)
    x = 6.9
    c.segment((x + 1.0, y), (x + 5.4, y), color=RAY, width=1.6)
    spots = [(r * math.cos(math.radians(t + 90 * k)), r * math.sin(math.radians(t + 90 * k)), q)
             for r, t, q in ((0.55, 0, 0.07), (0.8, 45, 0.09), (1.05, 22, 0.06), (1.05, 68, 0.06)) for k in range(4)]
    v = View(x + 2.95, y, 0.62, az=30, el=20)
    cube(c, v, (-0.5, -0.5, -0.5), (0.5, 0.5, 0.5), colour="#1D4ED8", fill=tint("#1D4ED8", 0.9), hidden=False)
    plate(c, x + 5.5, y)
    for u, w, _ in spots:
        p = slanted(x + 5.5, y, 1.0, [(u, w)])[0]
        c.segment((x + 3.35, y), p, color=tint(RAY, 0.55), width=0.6)
    for u, w, q in [*spots, (0, 0, 0.2)]:
        c.path(slanted(x + 5.5, y, 1.0, [(u + q * math.cos(t), w + q * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(24)]]), closed=True, color=None, fill="#2B2F36")
