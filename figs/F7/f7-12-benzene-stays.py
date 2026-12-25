"""F7, Chapter 12, fig:brk-benzene. The energy of a ring of six and of a ring of four on the way from one set of double bonds to the other."""

import math

import numpy as np
from _f7_12 import DARK, MIRROR, TURN, line, marble, page, plot, polar

from chb.figlib import FULL, figure

SPRING = 20 / 6                                            # the same for each bond


def filled(n):
    """The energy of n electrons in a ring of n clouds whose bonds are 1 + q and 1 - q in turn, as a number of |beta|."""
    def e(q):
        h = np.zeros((n, n))
        for k in range(n):
            h[k, (k + 1) % n] = h[(k + 1) % n, k] = -(1 + q * (-1) ** k)
        return 2 * float(np.linalg.eigvalsh(h)[:n // 2].sum())
    return e


def ring(c, at, r, n, shift):
    """A ring of n corners; shift = 0 has equal bonds, 1 and -1 have double bonds at every second side."""
    start = 90 if n == 6 else 45
    pts = [polar(r, start + 360 * k / n, at) for k in range(n)]
    for k in range(n):
        a, b = np.array(pts[k]), np.array(pts[(k + 1) % n])
        c.segment(tuple(a), tuple(b), color=DARK, width=1.4)
        if shift and (k % 2 == 0) == (shift > 0):
            m = np.array(at) - (a + b) / 2
            u = 0.11 * m / np.linalg.norm(m)
            c.segment(tuple(a + 0.18 * (b - a) + u), tuple(b - 0.18 * (b - a) + u), color=DARK, width=1.4)
    if not shift:
        c.circle(at, 0.55 * r, color=DARK, width=1.0, dash="dashed")


@figure("f7-12-benzene-stays", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of the energy over the shift q between two sets of double bonds. Left, a ring of six: the curve has one round valley in the middle. Right, a ring of four: the curve has a corner that points up in the middle and a valley on each side. Under each graph stand three rings, with double bonds, with equal bonds, and with double bonds at the other places.")
def two(c):
    page(c, FULL, 3.1)
    for n, x, color in ((6, 0.5, TURN), (4, 7.3, MIRROR)):
        f = filled(n)
        assert abs(f(0.3) - (-4 - 4 * math.sqrt(1 + 3 * 0.09) if n == 6 else -4 - 4 * 0.3)) < 1e-9

        def e(q, f=f, n=n):
            return f(q) - f(0) + n * SPRING * q * q / 2
        p = plot(c, (x, 2.1), (x + 5.1, 7.0), (-0.72, 0.72), (-0.85, 1.6), "q", "E")
        end = 0.5 if n == 6 else 0.62
        line(c, p, e, -end, end, color=color, width=2.6, n=125)
        if n == 6:
            assert e(0.05) > 0 < e(0.3)
            marble(c, p(0, 0))
        else:
            q0 = 4 / (n * SPRING)
            for s in (1, -1):
                marble(c, p(s * q0, e(q0)))
        for s in (-1, 0, 1):
            ring(c, (x + 2.55 + 1.75 * s, 0.95), 0.62, n, s)
        c.text((x + 0.95, 7.35), f"a ring of {'six' if n == 6 else 'four'}", size="small", tick=True)
