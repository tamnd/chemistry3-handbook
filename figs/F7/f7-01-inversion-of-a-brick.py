"""F7, Chapter 1, fig:kal-inversion-brick. The four pairs of corners of a brick, and one corner that goes through the middle."""

from _f7 import INVERSION, _spot, mark, page
from _f7_01 import BOX, box

from chb.figlib import FULL, figure

HALF = (1.5, 0.62, 0.9)


@figure("f7-01-inversion-of-a-brick", size=(FULL, 2.2), kind="drawing",
        alt="Two views of a brick that one can see through. Left, a purple arrow goes from a lower corner at the front through a small ring in the middle to the opposite corner, at the top and at the back. Right, four dotted purple lines through the middle join the eight corners in pairs, 1 with 1, 2 with 2, 3 with 3 and 4 with 4.")
def brick(c):
    page(c, FULL, 2.2)
    for k in range(2):
        v = (32, 22, 1.18, (3.4 + 6.7 * k, 3.1))
        near = sorted(((_spot([h * t for h, t in zip(HALF, p, strict=True)], *v)[::-1], p) for p in BOX), key=lambda t: -t[0][0])
        starts = [p for _, p in near[:4]]
        assert all(tuple(-t for t in p) not in starts for p in starts)
        parts = []
        for j, p in enumerate(starts[1:2] if k == 0 else starts):
            (a, _), (b, _) = (_spot([s * h * t for h, t in zip(HALF, p, strict=True)], *v) for s in (1, -1))
            if k == 0:
                parts.append((9, lambda a=a, b=b: c.arrow(a, b, color=INVERSION, width=1.6)))
                parts.append((9, lambda a=a, b=b: (c.label(a, "(x, y, z)", pos="below", gap=5), c.label(b, "(-x, -y, -z)", pos="above", gap=5))))
            else:
                parts.append((9, lambda a=a, b=b: c.segment(a, b, color=INVERSION, width=1.2, dash="dotted")))
                for q in (a, b):
                    way = -1 if q[0] < v[3][0] else 1
                    parts.append((9, lambda q=q, way=way, j=j, mid=v[3][1]: c.text((q[0] + 0.28 * way, q[1] + (0.12 if q[1] > mid else -0.12)), str(j + 1), gap=0)))
        ends = starts[1:2] if k == 0 else starts
        box(c, HALF, v, faces=False, dots=[q for p in ends for q in (p, tuple(-t for t in p))], more=[*parts, (10, lambda at=v[3]: mark(c, at, 1, 0.2))], tick=0.09)
        c.text((v[3][0], 0.35), ("one corner and its partner", "eight corners, four pairs")[k])
