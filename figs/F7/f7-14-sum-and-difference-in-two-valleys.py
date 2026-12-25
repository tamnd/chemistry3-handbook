"""F7, Chapter 14, fig:flx-sum. Two waves in one valley each, their sum and their difference. The waves are computed for the curve of fig:flx-valleys."""

import math

from _f7_14 import MIRROR, TURN, page, tint, wells

from chb.figlib import FULL, figure


@figure("f7-14-sum-and-difference-in-two-valleys", size=(FULL, 3.1), kind="graph",
        alt="On the left two waves, one in the left valley and one in the right valley. On the right their sum, which has two equal hills above the line, and their difference, which has one part below the line and one above and is zero in the middle.")
def waves(c):
    page(c, FULL, 3.1)
    x, v, _, (s, d, *_) = wells()
    left, right = (s - d) / math.sqrt(2), (s + d) / math.sqrt(2)
    assert max(abs(s - s[::-1])) < 1e-4 and max(abs(d + d[::-1])) < 1e-4 and abs(d[len(d) // 2]) < 1e-6
    for m, y, w, words in ((2.75, 5.2, left, "left"), (2.75, 1.6, right, "right"), (10.1, 5.2, s, "left plus right"), (10.1, 1.6, d, "left minus right")):
        sign = -1 if w is d else 1                                                  # left minus right, and not the other way round
        X, Y = (lambda a, m=m: m + 2.65 * a), (lambda q, y=y: y + 0.62 * q)
        c.path([(X(a), y - 0.75 + 1.35 * e / 2600) for a, e in zip(x, v, strict=True) if e < 2900], color="muted", width=1.0)
        for up, color in ((True, TURN), (False, MIRROR)):
            part = [(X(a), Y(max(sign * q, 0) if up else min(sign * q, 0))) for a, q in zip(x[::4], w[::4], strict=True)]
            if max(abs(q[1] - y) for q in part) > 0.05:
                c.path([(X(x[0]), y), *part, (X(x[-1]), y)], closed=True, color=None, fill=tint(color, 0.7))
        c.path([(X(a), Y(sign * q)) for a, q in zip(x[::4], w[::4], strict=True)], color="ink", width=1.6)
        c.segment((X(-0.95), y), (X(0.95), y), color="ink", width=0.7)
        c.text((m, y - 1.4), words, size="small")
    c.arrow((5.6, 5.35), (6.9, 5.35), width=1.6)
    c.arrow((5.6, 1.85), (6.9, 1.85), width=1.6)
    c.text((6.25, 5.7), "sum", size="small")
    c.text((6.25, 2.2), "difference", size="small")
    c.text((12.95, 6.9), "the lower level", size="small", pos="left", gap=0, color="mutedtext")
    c.text((12.95, 3.3), "a little higher", size="small", pos="left", gap=0, color="mutedtext")
