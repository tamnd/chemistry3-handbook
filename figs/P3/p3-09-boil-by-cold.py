"""P3, Chapter 9, fig:ice-flask-cold. A closed flask, upside down: cold water on its top makes the warm water in it boil."""

import math

from _p3_09 import GAS, GLASS, HEAT, ICE, POOL, STEAM, STEEL, WATER, bubble, page, rect, words

from chb.figlib import FULL, figure


@figure("p3-09-boil-by-cold", size=(FULL, 3.1), aspect="auto", kind="apparatus",
        alt="A round flask hangs upside down behind a screen, closed with a stopper. Its lower half is full of water with bubbles, over it is steam. A jug pours cold water on the round top, and drops hang inside under the glass.")
def cold(c):
    page(c, FULL, 3.1)
    x, y, r = 3.9, 4.1, 1.75
    y0 = -0.25
    arc = [(x + r * math.cos(a), y + r * math.sin(a)) for a in [math.radians(-105 + 1.0 * k) for k in range(391)] if a <= math.radians(285)]
    c.path(arc, closed=True, fill=GAS, color=None)
    low = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(172, 369)]
    c.path(low, closed=True, fill=POOL, color=None)
    n = r * math.sin(math.radians(15))
    foot = y - r * math.cos(math.radians(15))
    rect(c, x - n, 1.2, x + n, foot + 0.05, POOL, None)
    c.segment(low[0], low[-1], color=WATER, width=1.0)
    c.path([(x + n, 1.05), (x + n, foot)] + [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(-75, 256, 3)] + [(x - n, foot), (x - n, 1.05)], color="ink", width=1.4)
    c.path([(x - n + 0.03, 1.5), (x + n - 0.03, 1.5), (x + n - 0.12, 0.85), (x - n + 0.12, 0.85)], closed=True, fill="#4B5563", color="ink", width=0.8)
    for u, v, q in ((-0.9, -0.5, 0.13), (-0.3, -0.9, 0.17), (0.4, -0.4, 0.2), (0.9, -0.75, 0.14), (0.1, -1.4, 0.12), (-0.55, -0.1, 0.15), (1.1, -0.15, 0.12), (0.0, -1.9, 0.1)):
        bubble(c, x + u, y + v, q)
    for a in (55, 75, 95, 115, 130):
        c.circle((x + (r - 0.14) * math.cos(math.radians(a)), y + (r - 0.14) * math.sin(math.radians(a))), 0.08, n=16, fill=WATER, color=None)
    c.segment((0.5, 0.3), (0.5, 7.2), color=STEEL, width=3.5)
    c.path([(0.5, 3.0), (x - r - 0.05, 3.55)], color=STEEL, width=3.0)
    c.segment((0.1, 0.3), (6.9, 0.3), color="ink", width=1.2)
    c.path([(4.6, 7.3), (4.35, 6.9), (4.75, 6.35), (6.0, 6.7), (5.75, 7.5)], closed=True, fill="#CFE0F8", color="ink", width=1.0)
    c.path([(4.38, 6.92), (4.05, 6.5), (3.95, 5.95)], color=ICE, width=3.0, smooth=True)
    for s in (-1, 1):
        c.path([(x + 0.05 * s, 5.98)] + [(x + (r + 0.1) * math.sin(math.radians(s * a)), y + (r + 0.1) * math.cos(math.radians(a))) for a in range(6, 86, 8)], color=ICE, width=1.8)
    c.segment((6.75, 0.35), (6.75, 6.2), color="#60A5FA", width=3.0)
    words(c, 6.95, 0.75, "screen", "mutedtext", pos="right")
    for k, (t, col) in enumerate((("1. cold water on the glass", ICE), ("2. steam turns to drops", STEAM), ("3. the pressure falls", "ink"), ("4. the warm water boils", HEAT))):
        words(c, 7.3, 5.9 - 0.95 * k, t, col, pos="right")
    words(c, 7.3, 1.8, "no flame anywhere", "mutedtext", pos="right")
    assert y0 < 0 and GLASS
