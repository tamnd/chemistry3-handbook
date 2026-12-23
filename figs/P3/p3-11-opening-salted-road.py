"""P3, Chapter 11, fig:osm-opening. A frozen road some time after the salt truck: wet dark places round the grains."""

import math
import random

from _p3_11 import page, places, rect, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def blot(c, x, y, a, b, rng, **kw):
    """A wet place with an uneven edge, seen at a low angle."""
    k = [1 + 0.16 * rng.uniform(-1, 1) for _ in range(9)]
    pts = [(x + a * k[i % 9] * math.cos(2 * math.pi * i / 9), y + b * k[i % 9] * math.sin(2 * math.pi * i / 9)) for i in range(10)]
    c.path(pts, closed=True, smooth=True, **kw)


@figure("p3-11-opening-salted-road", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A white, icy road runs away from us between banks of snow at dusk. Far off drives an orange truck that throws grains behind it. In front, the ice has dark wet places, and in the middle of each lie a few grains of salt. "
            "A road sign shows minus 5 degrees Celsius.")
def opening(c):
    page(c, FULL, 3.4)
    rng = random.Random(7)
    rect(c, 0, 5.6, 13.46, 8.64, "#C9D6E6", None)
    rect(c, 0, 5.6, 13.46, 6.3, "#E6DFE0", None)
    c.path([(0, 5.9), (1.5, 6.25), (3.2, 5.95), (5.2, 6.15), (7.6, 5.9), (10.2, 6.3), (12.1, 6.0), (13.46, 6.15), (13.46, 5.4), (0, 5.4)], closed=True, fill="#9FB0C4", color=None)
    rect(c, 0, 0, 13.46, 5.7, "#F8FAFC", None)
    eye = 6.35                                        # where the road ends, with its two sides
    c.path([(0.3, 0), (13.1, 0), (eye + 0.62, 5.7), (eye - 0.62, 5.7)], closed=True, fill="#DCE4EC", color="#9FB3C8", width=0.8)
    for x0, x1 in ((0.3, eye - 0.62), (13.1, eye + 0.62)):
        s = -1 if x0 < eye else 1
        c.path([(x0, 0), (x1, 5.7), (x1 + 0.12 * s, 5.78), (x0 + 1.3 * s, 0.55), (x0 + 1.3 * s, 0)], closed=True, fill="white", color="#B9C7D6", width=0.7)
    spots = [(3.4, 0.95, 1.15, 0.42), (6.7, 0.72, 1.4, 0.46), (10.0, 1.05, 1.2, 0.42), (5.0, 1.95, 0.95, 0.3), (8.3, 2.0, 1.0, 0.3), (6.3, 2.85, 0.75, 0.2), (8.4, 3.1, 0.5, 0.14), (4.9, 3.15, 0.5, 0.14),
             (6.9, 3.8, 0.45, 0.11), (5.9, 4.2, 0.32, 0.08)]
    for x, y, a, b in spots:
        blot(c, x, y, a, b, rng, fill="#566270", color="#3F4A57", width=0.6)
        blot(c, x - 0.2 * a, y + 0.28 * b, 0.42 * a, 0.2 * b, rng, fill="#8494A6", color=None)
        n = max(3, round(9 * a))
        for u, v in places(n, (x - 0.55 * a, y - 0.5 * b, x + 0.55 * a, y + 0.4 * b), 0.13 * min(a, 1), seed=round(100 * x)):
            s = 0.075 * (0.45 + 0.55 * a)
            c.path([(u - s, v - s), (u + s, v - 0.8 * s), (u + 0.85 * s, v + s), (u - 0.9 * s, v + 0.8 * s)], closed=True, fill="white", color="#64748B", width=0.4)
    x, y = 6.45, 5.0                                  # the truck, seen from behind
    c.circle((x, y + 1.62), 0.5, n=40, fill=tint("#F59E0B", 0.6), color=None)
    rect(c, x - 0.52, y + 0.16, x + 0.52, y + 1.2, "#EA580C", "#7C2D12", 0.8)
    rect(c, x - 0.4, y + 1.2, x + 0.4, y + 1.5, "#FDBA74", "#7C2D12", 0.8)
    c.circle((x, y + 1.6), 0.1, n=20, fill="#F59E0B", color="#7C2D12", width=0.6)
    for d in (-0.4, 0.4):
        rect(c, x + d - 0.11, y, x + d + 0.11, y + 0.22, "#1F2937", None)
        rect(c, x + d - 0.07, y + 0.36, x + d + 0.07, y + 0.48, "#DC2626", None)
    for u, v in places(26, (x - 0.85, y - 0.62, x + 0.85, y + 0.05), 0.09, seed=5):
        c.circle((u, v), 0.028, n=8, fill="white", color="#64748B", width=0.4)
    c.segment((11.75, 3.2), (11.75, 5.9), color="#64748B", width=2.6)
    c.rounded_rect(10.85, 5.7, 12.65, 6.95, 0.15, color="#1E3A5F", width=1.4, fill="white")
    words(c, 11.75, 6.32, "−5 °C", "#1E3A5F", size="normalsize")
