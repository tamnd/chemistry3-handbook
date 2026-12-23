"""P3, Chapter 5, fig:low-heavy-soft. Lead and diamond: the springs, the atoms and the packets of energy."""

import random

from _p3_05 import HEAT, ball, page, rect, spring, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-05-heavy-soft-hard", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Two panels. Lead: large heavy balls on long thin springs, and under them ten boxes with several small packets of energy each. Diamond: small balls on short thick springs, and under them ten boxes, of which only two have "
            "one large packet.")
def two(c):
    page(c, FULL, 3.0)
    rng = random.Random(4)
    for x, name, r, col, turns, width, amp in ((3.35, "lead, 64.8", 0.5, "#6B7280", 6, 0.9, 0.17), (10.1, "diamond, 2.4", 0.24, "#374151", 3, 2.6, 0.13)):
        words(c, x, 7.2, name)
        for y in (5.0, 6.2):
            for i in range(4):
                p = x - 2.55 + 1.7 * i
                if i < 3:
                    spring(c, (p + r, y), (p + 1.7 - r, y), turns, amp, width, "#4B5563")
                if y < 6:
                    spring(c, (p, y + r), (p, y + 1.2 - r), max(2, turns - 3) if r > 0.4 else turns, amp, width, "#4B5563")
        for y in (5.0, 6.2):
            for i in range(4):
                ball(c, x - 2.55 + 1.7 * i, y, r, col)
        words(c, x, 3.85, "packets of energy", "mutedtext")
        for i in range(10):
            a = x - 3.0 + 1.22 * (i % 5)
            b = 1.95 if i < 5 else 0.75
            rect(c, a, b, a + 1.1, b + 1.08, "white", "muted", 0.8)
            if r > 0.4:
                for n in range(rng.choice((3, 4, 5, 6, 7, 8))):
                    u, v = a + 0.17 + 0.24 * (n % 4), b + 0.2 + 0.32 * (n // 4)
                    rect(c, u - 0.07, v - 0.07, u + 0.07, v + 0.07, HEAT, None)
            elif i in (3, 5):
                rect(c, a + 0.2, b + 0.15, a + 0.9, b + 0.85, HEAT, None)
    words(c, 3.35, 0.32, "many small ones", HEAT)
    words(c, 10.1, 0.32, "few large ones", HEAT)
    assert tint
