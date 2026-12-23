"""Q1, Chapter 2, fig:box-close-the-ring, the still picture of interactive/close-the-ring: 2.4 waves on a ring, seen from above. The wave is drawn outward and inward."""

from _q1_02 import FILL, INK, MINUS, PLUS, WALL, WIDE, math, np, page, text, tint

from chb.figlib import figure

H = 2.7
N = 2.4


@figure("q1-02-close-the-ring", size=(WIDE, H), kind="graph",
        alt="A ring seen from above. A wave runs around it, outward where the function is positive and inward where it is negative. After one round of 2.4 waves the end lies inside the ring, the beginning outside.")
def ring(c):
    page(c, WIDE, H)
    cx, cy, r, up = 3.6, 3.2, 2.05, 0.8
    c.circle((cx, cy), r, n=120, color=WALL, width=1.2)
    at = lambda u, h: (cx + (r + up * h) * math.sin(u), cy + (r + up * h) * math.cos(u))
    cuts = [0.0] + [(k + 0.5) * math.pi / N for k in range(5)] + [2 * math.pi]
    for a, b in zip(cuts, cuts[1:]):
        us = np.linspace(a, b, 40)
        plus = math.cos(N * (a + b) / 2) > 0
        col = PLUS if plus else MINUS
        top = [at(u, math.cos(N * u)) for u in us]
        c.path(top + [at(u, 0) for u in reversed(us)], closed=True, color=None, fill=tint(col, 0.84), layer=FILL)
        c.path(top, color=col, width=1.8, dash="solid" if plus else "dashed")
    c.point(at(0, 1), color=INK, r=2.8)
    c.point(at(2 * math.pi, math.cos(2 * math.pi * N)), color=INK, r=2.8, hollow=True)
    text(c, *at(0, 1), "beginning", INK, "above", gap=4)
    text(c, *at(2 * math.pi, math.cos(2 * math.pi * N)), "end", INK, "below", gap=5)
    text(c, 6.9, 5.0, "2.4 waves", INK, "right", gap=0, size="normalsize")
    text(c, 6.9, 4.3, "it does not close", INK, "right", gap=0)
