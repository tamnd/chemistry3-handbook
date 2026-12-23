"""E1, Chapter 12, fig:pil-coat-waits. The chains of a coat in the acid of the stomach and in the gut."""

import math

from _e1 import page
from _e1_12 import COAT, WATER, block, hashed, lens, tint, words

from chb.figlib import BACK, FILL, FULL, figure


def chain(c, x, y, w, swing, charged, seed):
    """A long chain with acid groups. A group with its hydrogen ion has a white ball, a charged one a minus."""
    pts = [(x + w * k / 40, y + swing * math.sin(0.55 * k + 6 * hashed(seed, 1)) + 0.4 * swing * math.sin(1.3 * k + seed)) for k in range(41)]
    c.path(pts, color=COAT, width=2.0)
    for k in range(4, 40, 8):
        p = pts[k]
        q = (p[0], p[1] + (0.24 if not charged or (k // 8 + seed) % 2 else -0.24))
        c.segment(p, q, color=COAT, width=1.0)
        if charged:
            c.circle(q, 0.13, color=None, fill="#B3471B", n=24)
            c.segment((q[0] - 0.07, q[1]), (q[0] + 0.07, q[1]), color="white", width=1.0)
        else:
            c.circle(q, 0.1, color="ink", width=0.5, fill="white", n=24)


@figure("e1-12-coat-that-waits", size=(FULL, 2.45), kind="particles",
        alt="Left, in the acid of the stomach: a whole tablet, and enlarged its coat with chains close together, each with small white balls, the hydrogen ions. Right, in the gut: the coat of the "
            "tablet has holes, and the chains carry minus signs, lie far apart and have water between them.")
def coat(c):
    page(c, FULL, 2.45)
    for k, (t, u) in enumerate((("in the acid of the stomach", "no charge: the chains stay together"), ("in the gut", "charged: they push each other away"))):
        x = 0.15 + 6.8 * k
        words(c, x + 3.2, 5.85, t)
        words(c, x + 3.2, 0.25, u, color="mutedtext")
        block(c, x, 0.65, x + 6.4, 4.1, color="muted", width=0.7, fill=tint(WATER, 0.88), layer=BACK)
        p = (x + 3.2, 4.95)
        if k:
            for a in range(9):
                c.path(lens(p, 2.6, 0.95)[7 * a:7 * a + 4], color=COAT, width=3.0)
            c.path(lens(p, 2.42, 0.8), closed=True, color="muted", width=0.5, fill="white")
        else:
            c.path(lens(p, 2.6, 0.95), closed=True, color=COAT, width=3.0, fill="white")
        c.path([(p[0] + 1.3, p[1] - 0.12), (x + 6.4, 4.1)], color="muted", width=0.6)
        c.path([(p[0] - 1.3, p[1] - 0.12), (x, 4.1)], color="muted", width=0.6)
        n = 3 if k else 5
        for j in range(n):
            chain(c, x + 0.3, 2.4 + (j - (n - 1) / 2) * (1.05 if k else 0.5), 5.8, 0.17 if k else 0.05, bool(k), j)
        for i in range(150 if k else 0):
            q = (x + 0.25 + 5.9 * hashed(i, 5), 0.85 + 3.05 * hashed(i, 6))
            if min(abs(q[1] - 2.4 - d) for d in (-1.05, 0, 1.05)) > 0.4:
                c.circle(q, 0.045, color=None, fill=WATER, n=12, layer=FILL)
