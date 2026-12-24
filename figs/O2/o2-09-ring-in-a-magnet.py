"""O2, Chapter 9, fig:bnz-magnet. The field of a ring current in a magnet, in a cut through the ring. The lines are those of a loop, computed."""

import math

import numpy as np
from _o2_09 import BRICK, OUT, WRONG, page, words

from chb.figlib import FULL, figure

H = 2.9
R = 1.0                                               # the ring in units of its own radius


def field(x, z, n=240):
    """The field (x and z) of a loop in the plane z = 0 that runs so that its field in the middle points down. No unit."""
    t = (np.arange(n) + 0.5) * 2 * math.pi / n
    dx, dy = x - R * np.cos(t), -R * np.sin(t)
    d3 = (dx * dx + dy * dy + z * z) ** 1.5
    lx, ly = -np.sin(t), np.cos(t)
    return -float(np.sum(ly * z / d3)), -float(np.sum((lx * dy - ly * dx) / d3))


def loop(x0):
    """The closed line of the field that starts in the plane of the ring at x0, outside of the wire."""
    p, h = [np.array([x0, 0.0])], 0.02
    for k in range(4000):
        q = p[-1]
        a = np.array(field(*q))
        a /= np.linalg.norm(a)
        b = np.array(field(*(q + h / 2 * a)))
        p.append(q + h * b / np.linalg.norm(b))
        if k > 40 and np.linalg.norm(p[-1] - p[0]) < 0.6 * h * 1.5:
            break
    return np.array(p)


@figure("o2-09-ring-in-a-magnet", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Long grey arrows point up: the field of the magnet. A flat ring lies across them, seen from the edge. Round each of its two ends run closed lines. Outside the ring, where the hydrogen "
            "atoms sit, these lines point up, with the magnet. In the middle of the ring they point down, against it.")
def magnet(c):
    page(c, FULL, H)
    x, y, u = 6.73, 3.85, 1.7
    for d in (-6.3, -5.5, 5.5, 6.3):
        c.path([(x + d, 0.75), (x + d, 6.95)], color="muted", width=1.6, arrow="->", layer=1)
    for x0 in (1.22, 1.5, 1.95, 2.75):
        q = loop(x0)
        for s in (1, -1):
            pts = [(x + s * u * a, y + u * b) for a, b in q]
            c.path(pts, color=OUT, width=1.1, layer=1)
            c.path(pts[:7], color=OUT, width=1.1, arrow="->")
            k = int(np.argmin(np.abs(q[len(q) // 4: 3 * len(q) // 4, 1]))) + len(q) // 4
            c.path(pts[k - 4:k + 3], color=OUT, width=1.1, arrow="->")
    c.path([(x, y + 1.9), (x, y - 1.9)], color=WRONG, width=1.6, arrow="->")
    c.path([(x - u, y), (x + u, y)], color=BRICK, width=5.0)
    for s in (1, -1):
        c.path([(x + s * u, y), (x + s * 1.78 * u, y)], color="ink", width=1.6)
        c.circle((x + s * 1.78 * u, y), 0.23, color="ink", fill="white", width=0.9, n=40)
        words(c, x + s * 1.78 * u, y, r"$\mathrm{H}$")
    words(c, x, 0.35, "against the magnet", WRONG)
    words(c, x - 4.9, 0.35, "with the magnet", OUT)
    words(c, x + 4.9, 0.35, "with the magnet", OUT)
