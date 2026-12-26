"""F7, Chapter 7, fig:apt-opening. A slip of paper with ten numbers in an open book."""

import math

from _f7_07 import DARK, PAPER, SHADE, SLIP, M, page

from chb.figlib import WIDE, figure


@figure("f7-07-opening-slip-with-ten-numbers", size=(WIDE, 2.5), kind="drawing",
        alt="An open book with grey lines of print. A narrow slip of paper lies across both pages. On it stand ten numbers: 15, 0, 1, 1, minus 1, minus 3, 0, 3, minus 1, 5, and in the corner the name O h.")
def slip(c):
    page(c, WIDE, 2.5)
    w, h = 2.54 * WIDE, 2.54 * 2.5
    mid = w / 2
    for s in (-1, 1):
        edge = [(mid + s * x, 0.55 + 0.28 * math.sin(math.pi * x / 4.9) - 0.12) for x in [0.1 * k for k in range(50)]]
        top = [(x, y + 5.35) for x, y in reversed(edge)]
        c.path(edge + top, closed=True, color=DARK, fill="white", width=1.1)
        for k in range(13):
            y = 5.45 - 0.36 * k
            length = 4.1 if k % 5 != 4 else 2.3
            a = mid + (0.35 if s > 0 else -4.45)
            c.segment((a, y), (a + length, y), color="light", width=1.6)
    c.segment((mid, 0.43), (mid, h - 0.55), color=DARK, width=1.2)
    a = math.radians(3)

    def p(x, y):
        return mid + x * math.cos(a) - y * math.sin(a), 3.0 + x * math.sin(a) + y * math.cos(a)

    shadow = [(x + 0.08, y - 0.1) for x, y in (p(-5.0, -0.85), p(5.0, -0.85), p(5.0, 0.85), p(-5.0, 0.85))]
    c.path(shadow, closed=True, color=None, fill=SHADE)
    rough = [p(-5.0 + 0.05 * (k % 2), -0.85 + 0.17 * k) for k in range(11)]
    c.path([*rough, p(5.0, 0.85), p(5.0, -0.85)], closed=True, color=DARK, fill=PAPER, width=1.0)
    for k, n in enumerate(SLIP):
        c.text(p(-4.35 + 0.93 * k, -0.18), str(n).replace("-", M), size="large")
    c.label(p(4.5, 0.48), r"\mathrm{O_h}", pos="center", color="mutedtext")
