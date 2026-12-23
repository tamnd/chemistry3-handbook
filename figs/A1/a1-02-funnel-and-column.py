"""A1, Chapter 2, fig:sep-funnel-column. One separation in a funnel, and many in a row in a column: two dyes that differ a little go apart."""

import math

from _a1 import INDICATOR
from _a1_02 import STRUT, TITRANT, box, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.9
N = 100
PA, PB = 0.50, 0.65                       # the chance to move on in one step


def share(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


A = [share(N, PA, k) for k in range(N + 1)]
B = [share(N, PB, k) for k in range(N + 1)]
assert abs(sum(A[:58]) - 0.93) < 0.01 and sum(B[58:]) > 0.92


@figure("a1-02-funnel-and-column", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a separating funnel with two layers; both dyes are in both layers, 50 and 65 of a hundred parts in the lower one. Middle: a column of many thin layers with two bands of "
            "colour, one above the other. Right: how much of each dye is at each height; the two hills hardly overlap.")
def both(c):
    page(c, FULL, H)
    x = 2.4
    way = [(x + 1.15 * math.sin(math.radians(t)) * (1 if t < 200 else 1), 4.2 + 1.35 * math.cos(math.radians(t))) for t in range(12, 160, 8)]
    left = [(2 * x - a, b) for a, b in reversed(way)]
    shape = [*way, (x + 0.12, 2.2), (x + 0.12, 1.5), (x - 0.12, 1.5), (x - 0.12, 2.2), *left]
    c.polygon(shape, fill="#DCEBFA", color=None)
    c.polygon([p for p in shape if p[1] > 4.1], fill="#F6E7A8", color=None)
    c.polygon(shape, fill=None, color="#4B5563", width=1.4)
    box(c, x - 0.3, 2.0, x + 0.3, 2.22, fill="#9CA3AF", color="#4B5563", width=0.9)
    for k in range(10):
        for colour, up, sx in ((INDICATOR, 5, -0.35), (TITRANT, 6.5, 0.35)):
            r = k % 5
            low = k < up
            c.circle((x + sx + 0.13 * (r - 2), (3.62 if low else 4.6) + (0.2 if k > 4 and low else 0) - (0.2 if k > 4 and not low else 0)), 0.055, n=12, fill=colour, color=None)
    lines(c, x, 0.75, ("one separation:", "both are everywhere"), color="mutedtext")
    go(c, (4.05, 4.0), (5.25, 4.0))
    x0, x1, lo, hi = 6.0, 7.3, 1.4, 6.6
    box(c, x0, lo, x1, hi, fill="#F8FAFC", color="#4B5563", width=1.3)
    dy = (hi - lo) / N
    top = max(A)
    for k in range(N):
        y = hi - (k + 1) * dy
        for data, colour in ((A, INDICATOR), (B, TITRANT)):
            if data[k] > 0.04 * top:
                box(c, x0 + 0.04, y, x1 - 0.04, y + dy, fill=tint(colour, 1 - 0.75 * data[k] / top), color=None)
    for k in range(1, 26):
        c.segment((x0, lo + k * (hi - lo) / 26), (x1, lo + k * (hi - lo) / 26), color="light", width=0.4)
    lines(c, (x0 + x1) / 2, 0.75, ("a hundred thin layers,", "one below the other"), color="mutedtext")
    g = 8.4
    c.segment((g, lo), (g, hi), color="ink", width=0.9)
    for data, colour, name, at in ((A, INDICATOR, "slower dye", 50), (B, TITRANT, "faster dye", 65)):
        c.path([(g + 2.0 * data[k] / top, hi - (k + 0.5) * dy) for k in range(N + 1) if data[k] > 0.002 * top], color=colour, width=1.8)
        c.text((g + 2.25, hi - (at + 0.5) * dy), STRUT + name, pos="right", color=colour)
