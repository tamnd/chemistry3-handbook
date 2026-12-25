"""P6, Chapter 9, fig:lef-check-three. A net with three lines at each point and one mark on each line."""

from _p6_09 import FULL, GREY, MARK, WAY, cos, page, pi, random, sin, tint
from chb.figlib import figure

A = 1.05


@figure("p6-09-check-count-with-three-lines", size=(0.8 * FULL, 2.2), kind="drawing",
        alt="A piece of a net of hexagons. At each point three lines meet. Each line has one blue mark, near one of its two ends. At each "
            "point one or two of the marks are near.")
def f(c):
    page(c, 0.8 * FULL, 2.2)
    centres = [(5.66 + A * 3**0.5 * (q + r / 2), 2.79 + A * 1.5 * r) for r in (0, 1, -1) for q in range(-3, 3)
               if -2.5 <= q + r / 2 <= 1.5 or r == 0 and abs(q) < 3]
    pts, lines = [], set()

    def name(p):
        for i, q in enumerate(pts):
            if abs(p[0] - q[0]) + abs(p[1] - q[1]) < 1e-6:
                return i
        pts.append(p)
        return len(pts) - 1
    for x, y in centres:
        ring = [name((x + A * sin(pi * k / 3), y + A * cos(pi * k / 3))) for k in range(6)]
        lines |= {tuple(sorted((ring[k - 1], ring[k]))) for k in range(6)}
    lines = sorted(lines)
    lot = [k for k in range(len(pts)) if sum(k in e for e in lines) == 3]
    rnd = random.Random(4)
    for _ in range(200000):
        near = [rnd.choice(e) for e in lines]
        while (bad := [k for k in lot if near_count(near, k) not in (1, 2)]):
            k = rnd.choice(bad)
            j = rnd.choice([i for i, e in enumerate(lines) if k in e])
            near[j] = sum(lines[j]) - near[j]
        break
    assert all(near_count(near, k) in (1, 2) for k in lot) and len(lot) > 10
    for (i, j), k in zip(lines, near):
        p, q = pts[k], pts[i + j - k]
        c.segment(p, q, color=GREY, width=0.9)
        c.circle((p[0] + 0.3 * (q[0] - p[0]), p[1] + 0.3 * (q[1] - p[1])), 0.12, color=WAY, fill=tint(WAY, 0.45), width=0.9, layer=MARK)
    for k, p in enumerate(pts):
        c.circle(p, 0.075, color="ink" if k in lot else GREY, fill="ink" if k in lot else "white", width=0.6, layer=MARK)


def near_count(near, k):
    return sum(n == k for n in near)
