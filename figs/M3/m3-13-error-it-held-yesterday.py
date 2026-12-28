"""M3, Chapter 13. The same load on two days, with a longer crack and a larger reach of its stress."""

import cmath
import math

from _m3 import BACK, CRACK, FILL, LINE, MARK, arrow, page, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-error-it-held-yesterday", size=(FULL, 3.2), kind="drawing",
        alt="Two equal sheets under the same pull, with the words first day and a later day. In the first the crack is short, and "
            "small red spots at its two ends show where the stress is more than one and a half times the mean. In the second the "
            "crack is three times as long, and the red spots are three times as large.")
def views(c):
    page(c, FULL, 3.2)
    def stress(x, y, a):
        """The stress along the pull beside a crack of the half length a in a wide sheet, for the pull 1 (Westergaard)."""
        z = complex(x, y)
        q = z * cmath.sqrt(1 - (a / z) ** 2)
        return (z / q).real + y * (-(a**2) / q**3).imag
    def reach(a, level=1.5):
        """The border of the part beside the right end of the crack in which the stress is above the level."""
        out = []
        for i in range(-150, 151):
            t = math.radians(i)
            f = lambda r: stress(a + r * math.cos(t), r * math.sin(t), a) - level
            r = 1e-5 * a
            if f(r) <= 0:
                continue
            while f(r) > 0:
                r *= 1.003
            out.append((r * math.cos(t), r * math.sin(t)))
        return out
    small, large = reach(0.45), reach(1.35)
    assert len(small) == len(large) and all(abs(3 * u[0] - v[0]) < 1e-9 for u, v in zip(small, large))
    for X, a, spot, day in ((3.5, 0.45, small, "the first day"), (9.95, 1.35, large, "a later day")):
        rect(c, X - 2.6, 1.95, X + 2.6, 6.1, colour=LINE, width=1.2, fill="#E5E7EB", layer=BACK)
        for d in (-1.9, 0, 1.9):
            arrow(c, X + d, 6.2, X + d, 6.85)
            arrow(c, X + d, 1.85, X + d, 1.2)
        for m in (-1, 1):
            c.path([(X + m * (a + u), 4.0 + v) for u, v in spot], closed=True, color=CRACK, width=0.6, fill=tint(CRACK, 0.6), layer=FILL)
        c.path([(X - a, 4.0), (X, 4.05), (X + a, 4.0), (X, 3.95)], closed=True, color="#111827", width=1.4, fill="#111827", layer=MARK)
        words(c, X, 7.4, rf"\textbf{{{day}}}")
    words(c, 0.9, 0.65, "red: more than 1.5 times the mean stress", pos="right", gap=0, colour=CRACK)
    says(c, 13.2, 0.65, "computed")
