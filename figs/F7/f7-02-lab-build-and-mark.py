"""F7, Chapter 2, fig:knd-lab-build. The three clay models of the lab, with toothpicks, a ball on each free end, and flags."""

import math

from _f7 import MIRROR, TURN, _spot, page
from _f7_02 import ring

from chb.figlib import FULL, figure

WOOD, ONE, TWO, PEA = "#C89B5A", "#9CA3AF", "#6CA6D9", "#F2F2EE"


def clay(c, v, big, small, picks, flags):
    """Balls of clay and toothpicks. big has places and colours, small places, picks pairs of places, flags (place, words, side)."""
    parts = []
    for a, b in picks:
        (p, z), (q, w) = _spot(a, *v), _spot(b, *v)
        parts.append(((z + w) / 2 - 0.05, lambda p=p, q=q: c.segment(p, q, color=WOOD, width=2.6)))
    for p, fill in big:
        q, z = _spot(p, *v)
        parts.append((z, lambda q=q, fill=fill: c.circle(q, 0.36, color="ink", fill=fill, width=0.9)))
    for p in small:
        q, z = _spot(p, *v)
        parts.append((z, lambda q=q: c.circle(q, 0.15, color="ink", fill=PEA, width=0.9)))
    for _, draw in sorted(parts, key=lambda part: part[0]):
        draw()
    for p, words, side in flags:
        (x, y), _ = _spot(p, *v)
        w, color = (1.25 if words == "mirror" else 1.2), MIRROR if words == "mirror" else TURN
        a, b = (x + 0.05, x + 0.05 + w) if side > 0 else (x - 0.05 - w, x - 0.05)
        c.path([(a, y - 0.22), (b, y - 0.22), (b, y + 0.22), (a, y + 0.22)], closed=True, color=color, fill="white", width=1.0)
        c.text(((a + b) / 2, y), words, size="footnotesize", color=color)


@figure("f7-02-lab-build-and-mark", size=(FULL, 2.7), kind="apparatus",
        alt="Three models of clay and toothpicks. Ammonia: a large ball on three legs with small balls, a toothpick upright in the top with a flag that says axis 3, and a flag that says mirror at each leg. Ethane: two large balls on one toothpick, each with three legs, and in the middle a small lump with three toothpicks across, with flags that say axis 2. Allene: three large balls in a row, a flat Y at one end and an upright Y at the other, and two toothpicks across in the middle ball.")
def models(c):
    page(c, FULL, 2.7)
    for x in (4.1, 9.0):
        c.segment((x, 0.2), (x, 6.6), color="light", width=0.7)
    # ammonia, on its three legs
    v = (15, 18, 1.0, (2.05, 3.6))
    legs = ring(3, 1.25, -0.95, 90)
    clay(c, v, [((0, 0, 0), TWO)], [*legs, (0, 1.85, 0)], [((0, 0, 0), p) for p in (*legs, (0, 1.85, 0))],
         [((0, 1.4, 0), "axis 3", 1)])
    for p, dx in ((legs[0], 0.2), (legs[1], -0.85), (legs[2], -0.2)):
        (a, b), _ = _spot(p, *v)
        c.path([(a + dx, b - 0.75), (a + dx + 1.1, b - 0.75), (a + dx + 1.1, b - 0.33), (a + dx, b - 0.33)], closed=True, color=MIRROR, fill="white", width=1.0)
        c.text((a + dx + 0.55, b - 0.54), "mirror", size="footnotesize", color=MIRROR)
    # ethane, lying, with the balls in the gaps
    v = (24, 16, 0.92, (6.55, 3.5))
    a = [(-0.9 - 0.45, *q[::2]) for q in ring(3, 1.1, 0, 90)]
    b = [(0.9 + 0.45, *q[::2]) for q in ring(3, 1.1, 0, 150)]
    ways = [(0, math.cos(math.radians(t)), math.sin(math.radians(t))) for t in (30 + 90, 90 + 90, 150 + 90)]
    ways = [(0, 1.45 * y, 1.45 * z) for _, z, y in ways]
    ends = [*ways, *[tuple(-t for t in w) for w in ways]]
    clay(c, v, [((-0.9, 0, 0), ONE), ((0.9, 0, 0), ONE)], [*a, *b, *ends, (0, 0, 0)], [((-0.9, 0, 0), (0.9, 0, 0)), *[((-0.9, 0, 0), p) for p in a], *[((0.9, 0, 0), p) for p in b], *[((0, 0, 0), p) for p in ends]], [])
    # allene, lying
    v2 = (24, 16, 0.86, (11.2, 3.5))
    y1 = [(-1.45 - 0.55, 0, s * 0.85) for s in (1, -1)]
    y2 = [(1.45 + 0.55, s * 0.85, 0) for s in (1, -1)]
    d = 1.5 / math.sqrt(2)
    two = [(0, s * d, t * d) for s in (1, -1) for t in (1, -1)]
    balls = [(-1.45, 0, 0), (0, 0, 0), (1.45, 0, 0)]
    clay(c, v2, [(p, ONE) for p in balls], [*y1, *y2, *two], [(balls[0], balls[1]), (balls[1], balls[2]), *[(balls[0], p) for p in y1], *[(balls[2], p) for p in y2], *[(balls[1], p) for p in two]], [])
    for view, places in ((v, [w for w in ends if w[1] > 0.5]), (v2, two[:2])):
        for p in places:
            (s, t), _ = _spot(p, *view)
            side = 1 if s > view[3][0] else -1
            o = s + side * (0.2 if side < 0 or view is v else -0.45) - (1.05 if side < 0 else 0)
            t += 0.22 if side > 0 and view is v2 else 0
            c.path([(o, t + 0.1), (o + 1.05, t + 0.1), (o + 1.05, t + 0.52), (o, t + 0.52)], closed=True, color=TURN, fill="white", width=1.0)
            c.text((o + 0.52, t + 0.31), "axis 2", size="footnotesize", color=TURN)
    for x, words in ((2.05, "ammonia"), (6.55, "ethane"), (11.2, "allene")):
        c.text((x, 0.4), words)
