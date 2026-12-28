"""Holes, slits and cracks for the figures of M3: the exact lines of force round a hole with the form of an ellipse, a plate, a crack.

A plate is pulled upwards with the stress 1. carried(x, y, a, b) is the force that crosses the plate between the middle line and the point (x, y),
for a hole with the half width a across the pull and the half height b. Lines of the same carried force are the lines of force. The formula is the
known solution of the plane problem with a conformal map; test() compares it with 1 + 2 a/b at the end of the hole and with zero on its edge.
"""

import cmath
import math

from _m3 import CRACK, LINE, soft

from chb.figlib import BACK, MAIN, tint


def carried(x, y, a, b):
    if abs(a - b) < 1e-3 * a:
        b = a * (1 - 1e-3)
    size, m = (a + b) / 2, (a - b) / (a + b)
    z = complex(x, y)
    w = z / size
    d = cmath.sqrt(w * w - 4 * m)
    t = (w + d) / 2
    if abs(t) < abs((w - d) / 2):
        t = (w - d) / 2
    f = size / 4 * (t - (2 + m) / t)
    df = size / 4 * (1 + (2 + m) / t**2) / (size * (1 - m / t**2))
    g = -size / 2 * (-t - 1 / (m * t) + (1 + m * m) * (1 + m) / m * t / (t * t - m))
    return (f + z * df.conjugate() + g.conjugate()).real


def edge(y, a, b):
    """The half width of the hole at the height y."""
    return a * math.sqrt(1 - (y / b) ** 2) if abs(y) < b else 0.0


def force_line(k, y, a, b, far=60.0):
    """The place x > 0 at the height y with the carried force k."""
    lo, hi = edge(y, a, b), far
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if carried(mid, y, a, b) < k else (lo, mid)
    return (lo + hi) / 2


def force_lines(c, x, y, width, height, a, b, n=12, colour="#1D4ED8", stroke=1.1):
    """n lines of force on a plate with the middle (x, y), and the hole."""
    c.polygon([(x + a * math.cos(2 * math.pi * i / 120), y + b * math.sin(2 * math.pi * i / 120)) for i in range(120)], fill="#ffffff", color=LINE, width=1.3, layer=MAIN)
    for i in range(n // 2):
        k = (i + 0.5) * width / n
        side = []
        for j in range(81):
            s = -1 + j / 40
            v = height / 2 * (abs(s) ** 1.6) * (1 if s > 0 else -1)
            side.append((force_line(k, v, a, b), v))
        for sign in (-1, 1):
            c.path([(x + sign * u, y + v) for u, v in side], color=colour, width=stroke)


def plate(c, x0, y0, x1, y1, colour="#4B5563", share=0.82):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=1.0, fill=tint(colour, share), layer=BACK)


def crack(c, x, y, length, opening=0.12, colour=CRACK, left=True, layer=MAIN):
    """A crack from the edge at (x, y) into the body, to the right when left is True."""
    s = 1 if left else -1
    c.polygon([(x, y + opening / 2), (x + s * length, y), (x, y - opening / 2)], fill="#ffffff", color=colour, width=1.3, layer=layer)


def path_of_crack(c, pts, colour=CRACK, width=2.0, times=2):
    c.path(soft(pts, times=times), color=colour, width=width)


def test():
    for a, b in ((1.0, 1.0), (1.0, 0.3), (1.0, 0.05)):
        h = 1e-6
        top = (carried(a + 2 * h, 0, a, b) - carried(a + h, 0, a, b)) / h
        rim = max(abs(carried(1.0000001 * a * math.cos(t / 10), 1.0000001 * b * math.sin(t / 10), a, b)) for t in range(16))
        print(a, b, top, 1 + 2 * a / b, rim, carried(200, 3, a, b))


if __name__ == "__main__":
    test()
