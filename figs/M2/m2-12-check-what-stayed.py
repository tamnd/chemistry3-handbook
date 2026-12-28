"""Two crystals before and after a reaction: in the first the frame stayed, in the second it was built anew."""

from _m2_making import *

SHAPE = ((-1.25, -0.55), (-0.55, -1.2), (0.85, -1.05), (1.3, 0.1), (0.75, 1.15), (-0.75, 1.0))
OTHERS = ((-1.0, -0.95), (0.2, -1.25), (1.2, -0.6), (1.05, 0.75), (0.0, 1.1), (-1.2, 0.35))


def clip(points, turn, k):
    """The piece of the line with the distance k from the middle that lies inside a polygon with its corners in order."""
    a = math.radians(turn)
    n, t = (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))
    cuts = []
    for p, q in zip(points, (*points[1:], points[0]), strict=True):
        u, v = p[0] * n[0] + p[1] * n[1] - k, q[0] * n[0] + q[1] * n[1] - k
        if (u < 0) != (v < 0):
            s = u / (u - v)
            z = (p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1]))
            cuts.append(z[0] * t[0] + z[1] * t[1])
    if len(cuts) != 2:
        return None
    lo, hi = min(cuts) + 0.12, max(cuts) - 0.12
    if hi - lo < 0.2:
        return None
    return [(k * n[0] + s * t[0], k * n[1] + s * t[1]) for s in (lo, hi)]


def crystal(c, x, y, shape, turn, gap, guests, ink):
    c.polygon([(x + p, y + q) for p, q in shape], fill=tint(ink, 0.9), color=ink, width=1.3)
    k = -4 * gap
    while k <= 4 * gap:
        line = clip(shape, turn, k)
        if line:
            c.segment((x + line[0][0], y + line[0][1]), (x + line[1][0], y + line[1][1]), color=ink, width=2.0)
        mid = clip(shape, turn, k + gap / 2)
        if guests and mid:
            (x0, y0), (x1, y1) = mid
            n = max(int(math.dist(*mid) / 0.42), 1)
            for j in range(n):
                s = (j + 0.5) / n
                c.circle((x + x0 + s * (x1 - x0), y + y0 + s * (y1 - y0)), guests, fill=tint(OTHER, 0.55), color=OTHER, width=0.6)
        k += gap


@figure("m2-12-check-what-stayed", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Two pairs of grains, before and after. Pair 1: both grains have the same outline and lines in the same direction; after the reaction the lines are closer together and the balls between them are smaller. Pair 2: after the reaction the grain has another outline, and its lines run in another direction.")
def stayed(c):
    page(c, FULL, 2.1)
    c.segment((6.72, 0.4), (6.72, 5.1), color=SOFT, width=0.8)
    for x, t in ((3.35, "1"), (10.1, "2")):
        words(c, x, 4.95, t)
        c.arrow((x - 0.35, 2.5), (x + 0.35, 2.5), color="ink", width=1.6)
        words(c, x - 1.75, 0.6, "before", colour="mutedtext")
        words(c, x + 1.75, 0.6, "after", colour="mutedtext")
    crystal(c, 1.6, 2.55, SHAPE, 25, 0.62, 0.15, TEAL)
    crystal(c, 5.1, 2.55, SHAPE, 25, 0.44, 0.08, TEAL)
    crystal(c, 8.35, 2.55, SHAPE, 25, 0.62, 0.15, TEAL)
    crystal(c, 11.85, 2.55, OTHERS, -50, 0.44, 0.08, TEAL)
