"""P4, Chapter 8, fig:pas-check-sign. Four steps in a gas, each before and at the pass."""

from _p4_08 import FORMED, FULL, INK, SMALL, card, math, np, page, text

from chb.figlib import figure

H = 2.9


def string(c, pts, closed=False, dash=None):
    n = len(pts)
    for i in range(n if closed else n - 1):
        c.segment(tuple(pts[i]), tuple(pts[(i + 1) % n]), color=INK, width=1.6)
    for a, b in dash or ():
        c.segment(tuple(a), tuple(b), color=FORMED, width=1.6, dash="dashed")
    for p in pts:
        c.circle(tuple(p), 0.13, n=30, color=INK, fill="#CBD5E1", width=1.0)


def ring(x, y, n, r, start=90):
    return [np.array([x + r * math.cos(math.radians(start + 360 * i / n)), y + r * math.sin(math.radians(start + 360 * i / n))]) for i in range(n)]


@figure("p4-08-check-sign", size=(FULL, H), kind="drawing",
        alt="Four pictures, A to D, each with a molecule on the left and its pass on the right. A: a chain of five atoms bends round to a ring. B: a molecule of two parts, and the parts far from each "
            "other. C: two separate molecules, and the two close together. D: a ring of four atoms, and the ring with one long open side.")
def signs(c):
    page(c, FULL, H)
    for i, name in enumerate("ABCD"):
        x, y = 0.05 + (i % 2) * 6.75, 3.8 - (i // 2) * 3.65
        card(c, x, y, x + 6.6, y + 3.4)
        text(c, x + 0.35, y + 3.0, name)
        c.arrow((x + 3.35, y + 1.6), (x + 4.05, y + 1.6), color=INK, width=1.2)
    y = 3.8 + 1.6
    string(c, [np.array([0.55 + 0.62 * i, y + (0.2 if i % 2 else -0.2)]) for i in range(5)])
    r = ring(5.35, y, 5, 0.62, 90 + 36)
    string(c, r[3:] + r[:3], dash=[(r[2], r[3])])
    x = 6.75
    string(c, [np.array([x + 0.7 + 0.55 * i, y + (0.17 if i % 2 else -0.17)]) for i in range(4)])
    a = [np.array([x + 4.45, y - 0.17]), np.array([x + 5.0, y + 0.17])]
    b = [np.array([x + 5.85, y - 0.17]), np.array([x + 6.35, y + 0.17])]
    string(c, a, dash=[(a[1], b[0])])
    string(c, b)
    y = 0.15 + 1.6
    string(c, [np.array([0.6, y + 0.6]), np.array([1.15, y + 0.85])])
    string(c, [np.array([2.2, y - 0.75]), np.array([2.75, y - 0.5])])
    a = [np.array([4.6, y - 0.25]), np.array([5.05, y + 0.1])]
    b = [np.array([5.65, y - 0.1]), np.array([6.15, y + 0.25])]
    string(c, a, dash=[(a[1], b[0])])
    string(c, b)
    string(c, ring(x + 1.75, y, 4, 0.55, 45), closed=True)
    q = [np.array([x + 4.75, y - 0.4]), np.array([x + 4.85, y + 0.42]), np.array([x + 5.65, y + 0.42]), np.array([x + 5.95, y - 0.4])]
    string(c, q, dash=[(q[3], q[0])])
