"""A2, Chapter 9, fig:exh-chain. OH groups in a thick solution, most of them bound, and in a thin one, most of them free."""

from _a2_09 import FULL, PROTON, WRONG, ball, figure, frame, math, page

THICK = [(3.2 + 1.9 * math.cos(math.radians(a)), 2.55 + 1.55 * math.sin(math.radians(a))) for a in (200, 172, 138, 103, 74, 40, 8, -22)]
FREE = ((2.45, 0.95, 60), (4.05, 2.35, 160))
THIN = ((1.2, 4.1, 200), (4.9, 4.0, 40), (3.3, 0.85, 310), (1.3, 1.5, 120))


def group(c, x, y, way, bound, tail):
    """One molecule: a tail for its frame, the oxygen atom and the hydrogen, which points in the direction `way` in degrees."""
    a, b = math.radians(way), math.radians(tail)
    pts = [(x + r * math.cos(b) + q * math.sin(b), y + r * math.sin(b) - q * math.cos(b)) for r, q in ((0.2, 0), (0.45, 0.1), (0.7, -0.1), (0.95, 0.1))]
    c.path(pts, color="ink", width=1.6)
    h = (x + 0.36 * math.cos(a), y + 0.36 * math.sin(a))
    ball(c, x, y, "O", r=0.22)
    c.circle(h, 0.13, color=PROTON if bound else WRONG, fill="white", width=1.6)
    return h


@figure("a2-09-chain-of-oh", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Two boxes. Left, a thick solution with ten OH groups: seven of them point with a dashed line to the oxygen atom of a neighbour, and three are "
            "free. Right, a thin solution with five OH groups: one of them is bound, and four are free.")
def chain(c):
    page(c, FULL, 2.35)
    frame(c, 0.1, 0.1, 6.45, 5.3, "thick: 7 of 10 are bound")
    frame(c, 7.0, 0.1, 13.35, 5.3, "thin: 1 of 5 is bound")
    for i, p in enumerate(THICK):
        out = math.degrees(math.atan2(p[1] - 2.55, p[0] - 3.2))
        if i < 7:
            q = THICK[i + 1]
            d = math.dist(p, q)
            h = group(c, *p, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), True, out)
            e = (q[0] - 0.24 * (q[0] - p[0]) / d, q[1] - 0.24 * (q[1] - p[1]) / d)
            c.segment((h[0] + 0.14 * (q[0] - p[0]) / d, h[1] + 0.14 * (q[1] - p[1]) / d), e, color=PROTON, width=1.0, dash="dashed")
        else:
            group(c, *p, out - 100, False, out)
    for x, y, a in FREE:
        group(c, x, y, a, False, a + 110)
    p, q = (9.6, 2.7), (10.75, 2.9)
    h = group(c, *p, 10, True, 190)
    c.segment((h[0] + 0.14, h[1] + 0.02), (q[0] - 0.24, q[1] - 0.04), color=PROTON, width=1.0, dash="dashed")
    group(c, *q, 60, False, -40)
    for x, y, a in THIN[1:]:
        group(c, 6.9 + x, y, a, False, a + 110)
