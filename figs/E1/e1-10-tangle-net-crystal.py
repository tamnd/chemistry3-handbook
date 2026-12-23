"""E1, Chapter 10, fig:glu-tangle-net-crystal. Three ways to order long chains."""

import random

from _e1_10 import CHAIN, GLUE_EDGE, arc, coil, felt, page, smooth, words

from chb.figlib import FULL, figure


@figure("e1-10-tangle-net-crystal", size=(FULL, 2.35), kind="particles",
        alt="Three frames with teal lines. Left, tangle: lines that wind about, with nothing between them. Middle, net: the same lines, tied together by short thick brown bonds with a dot at each end. "
            "Right, crystals: three blocks in which the lines lie side by side, and loose loops between the blocks.")
def three(c):
    page(c, FULL, 2.35)
    y0, y1, w = 1.35, 5.3, 4.15
    for k, (name, note) in enumerate((("tangle", "only the knots hold"), ("net", "bonds tie the chains"), ("crystals", "with tangle between them"))):
        x0 = 0.1 + 4.55 * k
        x1 = x0 + w
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.9)
        words(c, x0 + w / 2, 5.65, name)
        words(c, x0 + w / 2, 0.75, note)
        if k < 2:
            lines = felt(c, x0 + 0.1, y0 + 0.1, x1 - 0.1, y1 - 0.1, 9, 8, 34, 0.36, turn=80)
        if k == 1:
            rng, done = random.Random(2), []
            while len(done) < 13:
                a, b = rng.sample(range(len(lines)), 2)
                p, q = rng.choice(lines[a]), rng.choice(lines[b])
                d = ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5
                if 0.22 < d < 0.4 and all((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2 > 0.5 for s in done):
                    done.append(p)
                    c.segment(p, q, color=GLUE_EDGE, width=2.4)
                    c.point(p, color=GLUE_EDGE)
                    c.point(q, color=GLUE_EDGE)
        if k == 2:
            crystals(c, x0, y0)


def crystals(c, x0, y0):
    """Three blocks of straight pieces with folds at their ends. From the free ends the chains wind about between the blocks."""
    n, gap, h = 7, 0.17, 1.25
    blocks = ((x0 + 0.45, y0 + 2.2), (x0 + 2.55, y0 + 1.6), (x0 + 0.75, y0 + 0.4))

    def free(x, y):
        return x0 + 0.1 < x < x0 + 4.05 and y0 + 0.1 < y < y0 + 3.85 and not any(a - 0.12 < x < a + gap * (n - 1) + 0.12 and b - 0.16 < y < b + h + 0.16 for a, b in blocks)
    for m, (bx, by) in enumerate(blocks):
        for i in range(n):
            c.segment((bx + gap * i, by), (bx + gap * i, by + h), color=CHAIN, width=1.1)
        for i in range(n - 1):
            y, s = (by + h, 1) if i % 2 == 0 else (by, -1)
            c.path(arc((bx + gap * (i + 0.5), y), gap / 2, 0.1 * s, 0, 180, 12), color=CHAIN, width=1.1)
        for k, (x, y, s) in enumerate(((bx, by, -1), (bx + gap * (n - 1), by + h, 1))):
            c.path(smooth([(x, y), *coil(free, (x, y + 0.2 * s), 26, 0.26, 10 * m + k, 75)]), color=CHAIN, width=1.1)
    felt(c, x0 + 0.1, y0 + 0.1, x0 + 4.05, y0 + 3.85, 4, 12, 30, 0.26, width=1.1, inside=free, turn=75)
