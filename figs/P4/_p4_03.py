"""Shared by the figures of P4, Chapter 3: run 26 of 1921, the fits of the chapter, small signs.

The fits are least squares by the method of Gauss and Newton, with the numpy of the book tool and nothing else. The numbers of
the text are checked here and in the programs of the figures with an `assert`.
"""

import math
from types import SimpleNamespace

from _p4_01 import (BACK, CM, END, FILL, FORMED, FORWARD, FULL, GONE26, GREY, HIDDEN, P26, START, T26, UNDER, USED, WIDE, card, dots,
                    frame, lines, np, page, rings, tint)

C26 = START - GONE26                                   # mmHg, what is left


def line(x, y, w=None):
    """The line a + b x through the points with the weights w: a, b, their uncertainties ua and ub from the scatter, the
    residuals r (reading minus line) and the scatter s."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    w = np.ones_like(x) if w is None else np.asarray(w, float)
    m = np.vstack([np.ones_like(x), x]).T
    inv = np.linalg.inv(m.T @ (w[:, None] * m))
    a, b = inv @ m.T @ (w * y)
    r = y - a - b * x
    s2 = float((w * r * r).sum()) / (len(x) - 2)
    return SimpleNamespace(a=float(a), b=float(b), ua=math.sqrt(inv[0, 0] * s2), ub=math.sqrt(inv[1, 1] * s2), r=r, s=math.sqrt(s2))


def fit(f, x, y, start, hold=(), w=None):
    """The best curve f(x, *b) from the start b; the numbers at the places `hold` stay as they are. Gives b, u, r, s, Q and the
    table of variances C of the free numbers."""
    x, y, b = np.asarray(x, float), np.asarray(y, float), np.array(start, float)
    w = np.ones_like(x) if w is None else np.asarray(w, float)
    free, lam = [i for i in range(len(b)) if i not in hold], 1e-3

    def cost(q):
        return float((w * (y - f(x, *q)) ** 2).sum())
    for _ in range(300):
        jac = np.empty((len(x), len(free)))
        for j, i in enumerate(free):
            h = 1e-6 * max(abs(b[i]), 1e-3)
            up, down = b.copy(), b.copy()
            up[i] += h
            down[i] -= h
            jac[:, j] = (f(x, *up) - f(x, *down)) / (2 * h)
        r = y - f(x, *b)
        a = jac.T @ (w[:, None] * jac)
        step = np.linalg.solve(a + lam * np.diag(np.diag(a)), jac.T @ (w * r))
        q = b.copy()
        q[free] += step
        if cost(q) <= cost(b):
            b, lam = q, lam * 0.3
            if np.abs(step / b[free]).max() < 1e-10:
                break
        else:
            lam *= 5
    s2 = cost(b) / (len(x) - len(free))
    cov = np.linalg.inv(a) * s2
    return SimpleNamespace(b=b, u=np.sqrt(np.diag(cov)), r=y - f(x, *b), s=math.sqrt(s2), Q=cost(b), C=cov)


def left(t, c0, k):
    """What is left in an order of one."""
    return c0 * np.exp(-k * np.asarray(t, float))


def gone(t, e, a, k):
    """What has reacted, with the end e."""
    return e - a * np.exp(-k * np.asarray(t, float))


SHAPES = {0: lambda q, t: np.maximum(0, 1 - q * t), 1: lambda q, t: np.exp(-q * t), 2: lambda q, t: 1 / (1 + q * t)}


def law(order, t, c):
    """The best curve c0 g(q t) of an order, with c0 and q free: c0, q and the residuals. For each q the best c0 has a formula, and
    q is found by a search that gets finer. interactive/residual-reader does the same."""
    t, c, g = np.asarray(t, float), np.asarray(c, float), SHAPES[order]

    def best(q):
        e = g(q, t)
        c0 = float((c * e).sum() / (e * e).sum())
        return float(((c - c0 * e) ** 2).sum()), c0
    lo, hi = 1e-4, (0.1 if order == 0 else 0.6)
    for _ in range(12):
        qs = np.linspace(lo, hi, 41)
        i = int(np.argmin([best(q)[0] for q in qs]))
        lo, hi = qs[max(0, i - 1)], qs[min(40, i + 1)]
    q = float((lo + hi) / 2)
    c0 = best(q)[1]
    return SimpleNamespace(c0=c0, q=q, r=c - c0 * g(q, t), Q=best(q)[0], s=math.sqrt(best(q)[0] / (len(t) - 2)),
                           f=lambda x: float(c0 * g(q, np.asarray(x, float))))


def valley(t, c, k, level):
    """The two c0 on the line Q = level at this k, or None; and the floor and the best c0 at this k."""
    e = np.exp(-k * np.asarray(t, float))
    see = float((e * e).sum())
    c0 = float((np.asarray(c) * e).sum() / see)
    q = float(((c - c0 * e) ** 2).sum())
    h = math.sqrt((level - q) / see) if level > q else None
    return (None if h is None else (c0 - h, c0 + h)), q, c0


def ring(t, c, level, k0, k1, n=2400):
    """The closed line Q = level in the map of k and c0."""
    up, down = [], []
    for k in np.linspace(k0, k1, n):
        both = valley(t, c, k, level)[0]
        if both:
            down.append((k, both[0]))
            up.append((k, both[1]))
    return up + down[::-1]


NOTE1 = line(T26, np.log(C26))
WLINE = line(T26, np.log(C26), C26 ** 2)
NOTE2 = fit(left, T26, C26, (340, 0.09))
NOTE3 = fit(gone, T26, GONE26, (330, 340, 0.09))
EARLY = T26 <= 18
NOTE4 = line(T26[EARLY], np.log(END - P26[EARLY]))
R3 = float(NOTE3.C[0, 2] / NOTE3.u[0] / NOTE3.u[2])     # the correlation of the end and k
K1, K2, K3, K4 = -NOTE1.b, float(NOTE2.b[1]), float(NOTE3.b[2]), -NOTE4.b
U1, U2, U3, U4 = NOTE1.ub, float(NOTE2.u[1]), float(NOTE3.u[2]), NOTE4.ub
assert [f"{k:.4f}" for k in (K1, K2, K3, K4)] == ["0.0900", "0.0914", "0.0923", "0.0973"]
assert [f"{u:.4f}" for u in (U1, U2, U3, U4)] == ["0.0003", "0.0002", "0.0003", "0.0007"]
assert f"{-WLINE.b:.4f}" == "0.0914" and round(R3, 2) == -0.88 and round(NOTE3.Q, 2) == 1.50 and round(NOTE2.Q, 1) == 2.8
RUN, URUN = 0.0916, 0.0006                             # 1/min, what the chapter writes for this run


def bar(c, f, x, y, u, color="ink", r=2.2, hollow=False, cap=0.09, width=1.0):
    """A dot at (x, y) of a frame with a bar of u to both sides along x."""
    a, b = f(x - u, y), f(x + u, y)
    c.segment(a, b, color=color, width=width)
    for p in (a, b):
        c.segment((p[0], p[1] - cap), (p[0], p[1] + cap), color=color, width=width)
    c.point(f(x, y), color=color, r=r, hollow=hollow)


def zero(c, f, color="ink"):
    """The line of zero in a plot of residuals."""
    c.segment(f(f.xr[0], 0), f(f.xr[1], 0), color=color, width=0.7)


def left_over(c, f, xs, rs, color=USED, r=1.7, hollow=False, sticks=True):
    """Residuals as dots on thin sticks from the line of zero."""
    zero(c, f)
    for x, y in zip(xs, rs, strict=True):
        if sticks:
            c.segment(f(x, 0), f(x, y), color=tint(color, 0.45), width=0.7)
        c.point(f(x, y), color=color, r=r, hollow=hollow)


__all__ = ["BACK", "C26", "CM", "EARLY", "END", "FILL", "FORMED", "FORWARD", "FULL", "GONE26", "GREY", "HIDDEN", "K1", "K2", "K3", "K4",
           "NOTE1", "NOTE2", "NOTE3", "NOTE4", "P26", "R3", "RUN", "START", "T26", "U1", "U2", "U3", "U4", "UNDER", "URUN", "USED",
           "WIDE", "WLINE", "bar", "card", "dots", "fit", "frame", "gone", "law", "left", "left_over", "line", "lines", "math", "np",
           "page", "ring", "rings", "tint", "valley", "zero"]
