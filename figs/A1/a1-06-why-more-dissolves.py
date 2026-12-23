"""A1, Chapter 6, fig:act-why-more. A solid in pure water and in salt water without a common ion."""

import numpy as np
from _a1_01 import places
from _a1_06 import MINUS, PLUS, STRUT, ion, page, tint

from chb.figlib import FULL, figure


@figure("a1-06-why-more-dissolves", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Two vessels with the same crystal at the bottom. In pure water four dissolved ions stand above it, with four arrows out and four arrows back. In salt water eight ions of the solid stand "
            "in a crowd of pale ions of the salt.")
def more(c):
    page(c, FULL, 2.5)
    for x0, head, foot, n in ((0.3, "pure water", "each ion counts fully", 0), (7.0, "salt water", "each ion counts for less", 22)):
        x1, top = x0 + 6.1, 5.0
        c.polygon([(x0, 0.8), (x1, 0.8), (x1, top), (x0, top)], fill="#EAF4F9", color=None)
        c.path([(x0, 5.45), (x0, 0.8), (x1, 0.8), (x1, 5.45)], color="ink", width=1.4)
        c.segment((x0, top), (x1, top), color="#2F7FB5", width=0.8)
        for r in range(3):
            for k in range(10):
                x, y = x0 + 1.28 + 0.4 * k, 1.03 + 0.4 * r
                if r == 2 and k in (0, 9):
                    continue
                s = 1 if (r + k) % 2 else -1
                ink = PLUS if s > 0 else MINUS
                c.circle((x, y), 0.19, n=26, fill=tint(ink, 0.45), color="ink", width=0.6)
                c.segment((x - 0.09, y), (x + 0.09, y), color="ink", width=0.9)
                if s > 0:
                    c.segment((x, y - 0.09), (x, y + 0.09), color="ink", width=0.9)
        many = 8 if n else 4
        spots = places(many + n, lambda a, b: True, (x0 + 0.35, 2.55, x1 - 0.35, 4.75), 0.47, 5)
        order = sorted(range(len(spots)), key=lambda j: (j * 7) % len(spots))
        for m, j in enumerate(order):
            a, b = spots[j]
            s = 1 if m % 2 else -1
            if m < many:
                ink = PLUS if s > 0 else MINUS
                c.circle((a, b), 0.2, n=26, fill=tint(ink, 0.45), color="ink", width=0.9)
                c.segment((a - 0.1, b), (a + 0.1, b), color="ink", width=1.0)
                if s > 0:
                    c.segment((a, b - 0.1), (a, b + 0.1), color="ink", width=1.0)
            else:
                ion(c, a, b, s, 0.17, faint=True, width=0.6)
        c.text(((x0 + x1) / 2, 5.95), STRUT + head)
        c.text(((x0 + x1) / 2, 0.35), STRUT + foot, color="mutedtext")
    assert np.pi > 3
