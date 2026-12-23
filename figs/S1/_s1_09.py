"""Shared by the pictures of Chapter 9 of S1: a tray, a heap, a jar that tilts, a jug that pours, honey, and grains as a hand lens shows them.

The top of water is flat in every picture, whatever the jar does. The top of sand, salt and sugar has a slope, and no slope of a loose
heap is steeper than SLOPE: dry sand stays at up to about 35 degrees."""

import math
import random

import numpy as np
from _s1 import INK, PEOPLE, WATER, WATER_EDGE, Art, box, dense, inside, oval, page, spline, tube

SLOPE = 32.0                                              # the side of a heap, in degrees
# fill, outline, colour of the dots
HEAPS = {
    "sand": ("#E8CB92", "#8F6A2C", "#B98F4A"),
    "salt": ("#FFFFFF", "#7C8797", "#B9C2CE"),
    "sugar": ("#FBEFD9", "#A5835A", "#D9BC92"),
    "powder": ("#FFFDF8", "#A5835A", None),
}


def cut(poly, p, slope=0.0):
    """The part of a polygon that lies below the line through p with this slope in degrees."""
    t = math.tan(math.radians(slope))
    q = np.asarray(poly, float)
    h = q[:, 1] - p[1] - t * (q[:, 0] - p[0])
    out = []
    for i in range(len(q)):
        j = (i + 1) % len(q)
        if h[i] <= 0:
            out.append(q[i])
        if (h[i] < 0) != (h[j] < 0):
            out.append(q[i] + (q[j] - q[i]) * h[i] / (h[i] - h[j]))
    return np.array(out)


def area(p):
    x, y = np.asarray(p, float).T
    return 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))


def level(poly, part, slope=0.0):
    """The height over the middle of the polygon at which the line leaves this part of it below."""
    q = np.asarray(poly, float)
    x = q[:, 0].mean()
    lo, hi = q[:, 1].min() - 3, q[:, 1].max() + 3
    for _ in range(50):
        m = (lo + hi) / 2
        r = cut(q, (x, m), slope)
        lo, hi = (m, hi) if len(r) < 3 or area(r) < part * area(q) else (lo, m)
    return (x, (lo + hi) / 2)


def dots(a, poly, what, seed=1, gap=0.13):
    """The small dots of sand, salt or sugar, on a net in centimetres, so that all heaps have the same."""
    if HEAPS[what][2] is None:
        return
    rng = random.Random(seed)
    q = a.T(poly)
    (x0, y0), (x1, y1) = q.min(axis=0), q.max(axis=0)
    for y in np.arange(y0, y1, gap):
        for x in np.arange(x0, x1, gap):
            p = (x + rng.uniform(-0.05, 0.05), y + rng.uniform(-0.05, 0.05))
            if inside(q, oval(p, 0.045, 0.045, n=8)).all():
                Art(a.c).dot(p, rng.uniform(0.016, 0.03), HEAPS[what][2])


def fill(a, poly, what, p, slope=0.0, seed=1):
    """What stands in a thing. `poly` is the inside of the thing in the units of a. p and the slope of the top are in centimetres of the page."""
    q = cut(a.T(poly), p, slope)
    b = Art(a.c)
    if what == "water":
        b.shape(q, WATER, None)
    else:
        b.shape(q, HEAPS[what][0], None)
        dots(b, dense(q, 0.1), what, seed)
    n = a.T(poly)
    t = math.tan(math.radians(slope))
    on = [r for r in q if abs(r[1] - p[1] - t * (r[0] - p[0])) < 1e-6]
    if len(on) > 1:
        on.sort(key=lambda r: r[0])
        b.stroke([on[0], on[-1]], WATER_EDGE if what == "water" else HEAPS[what][1], 1.5, soft=False)
    return n


GLASSY, RIM, LID = "#F2F8FB", "#5B7C93", "#3F78B5"
JAR = box(-0.85, 0.0, 0.85, 2.0, 0.22)


def jar(a, what, slope=None, part=0.36, seed=1, wrong=None):
    """A closed jar of clear plastic, 2.4 units high, with a wide blue lid under a strip of tape. The top of water is flat. For sand, salt and
    sugar `slope` is the slope of the top on the page; without it the top tilts with the jar. `wrong` gives water a slope, for a problem."""
    turn, up = 0.0, a
    while up:
        turn, up = turn + math.degrees(up.turn), up.up
    s = wrong or 0.0 if what == "water" else turn if slope is None else slope
    a.shape(JAR, GLASSY, None)
    inner = box(-0.8, 0.05, 0.8, 1.95, 0.18)
    q = a.T(inner)
    fill(a, inner, what, level(q, part, s), s, seed)
    a.shape(JAR, "none", RIM, 1.6)
    a.stroke([(-0.62, 0.35), (-0.62, 1.55)], "#FFFFFF", 2.6, soft=False)
    a.shape(box(-0.92, 2.0, 0.92, 2.4, 0.08), LID, "#22456E", 1.3)
    a.shape(box(-0.22, 1.72, 0.22, 2.46, 0.03), "#F6E7A8", "#A08A3A", 0.9)


JUG = np.array([(-0.65, 0.0), (0.65, 0.0), (0.72, 1.9), (1.0, 2.3), (-0.7, 2.3)])


def jug_of(a, what, tip=True):
    """The clear jug of the book with water, sand or sugar in it. With `tip` it stands at the lip and pours; the lip is at (1, 2.3)."""
    a.stroke([(-0.6, 1.9), (-1.25, 1.75), (-1.2, 0.8), (-0.6, 0.55)], "#46505C", 3.4)
    a.shape(JUG, "#EDF6FA", None)
    lip, q = a.T((1.0, 2.3))[0], a.T(JUG)
    if tip:
        side = 1 if q[:, 0].mean() > lip[0] else -1
        fill(a, JUG, what, lip - (0, 0.03), 0.0 if what == "water" else side * 24.0)
    a.shape(JUG, "none", "#46505C", 1.3)
    return lip


def stream(c, p, to, what, w=0.13):
    """What runs from the lip p down to `to`."""
    a = Art(c)
    q = tube([p, (0.5 * (p[0] + to[0]) + 0.35 * (to[0] - p[0]), 0.6 * p[1] + 0.4 * to[1]), to], w, 0.9 * w)
    if what == "water":
        a.shape(q, WATER, WATER_EDGE, 0.8)
        return
    a.shape(q, HEAPS[what][0], HEAPS[what][1], 0.7)


def tray(a, w=1.0):
    """A flat grey tray seen a little from above, 2 w units wide, round (0, 0), with a low rim."""
    a.shape([(-w, -0.3 * w), (w, -0.3 * w), (0.8 * w, 0.3 * w), (-0.8 * w, 0.3 * w)], "#8E9BAE", "#46505C", 1.3)
    a.shape([(-0.92 * w, -0.25 * w), (0.92 * w, -0.25 * w), (0.74 * w, 0.25 * w), (-0.74 * w, 0.25 * w)], "#D7DEE8", "#6B7789", 0.9)


def pool(a, w):
    """Water that lies flat on a tray."""
    a.shape(spline([(-w, 0.0), (-0.62 * w, 0.2 * w), (0.1 * w, 0.24 * w), (0.75 * w, 0.18 * w), (w, -0.02 * w), (0.6 * w, -0.2 * w), (-0.1 * w, -0.16 * w), (-0.7 * w, -0.21 * w)]), WATER, WATER_EDGE, 1.2)
    a.stroke([(-0.5 * w, 0.06 * w), (-0.2 * w, 0.1 * w), (0.1 * w, 0.09 * w)], "#FFFFFF", 2.0)


def heap(a, what, w=1.0, seed=1, slope=SLOPE):
    """A heap, 2 w units wide, its foot round (0, 0), with sides that are as steep as a loose heap can be."""
    h = w * math.tan(math.radians(slope))
    p = np.array([*spline([(-w, 0.0), (-0.55 * w, 0.44 * h), (-0.12 * w, 0.89 * h), (0.0, 0.95 * h), (0.12 * w, 0.89 * h), (0.55 * w, 0.44 * h), (w, 0.0)], closed=False),
                  *[(w * math.cos(t), -0.13 * w * math.sin(t)) for t in np.linspace(0.1, math.pi - 0.1, 24)]])
    a.shape(p, HEAPS[what][0], None)
    dots(a, dense(p, 0.1 / a.size), what, seed)
    a.shape(p, "none", HEAPS[what][1], 1.4)
    return h


HONEY, HONEY_EDGE = "#F0A92E", "#9C5F0E"


def honey(a, w, h):
    """Honey on a plate: 2 w units wide and h high in the middle."""
    a.shape(spline([(-w, 0.0), (-0.72 * w, 0.62 * h), (0, h), (0.72 * w, 0.62 * h), (w, 0.0), (0.6 * w, -0.13 * w), (-0.6 * w, -0.13 * w)]), HONEY, HONEY_EDGE, 1.3)
    a.stroke([(-0.55 * w, 0.52 * h), (-0.3 * w, 0.7 * h), (-0.05 * w, 0.76 * h)], "#FFE7AE", 2.4)


def plate(a, w=1.0):
    a.shape(oval((0, 0), w, 0.27 * w, n=60), "#FFFFFF", "#4C4A55", 1.3)
    a.shape(oval((0, 0.02 * w), 0.78 * w, 0.18 * w, n=60), "#F4F6F9", "#2F6DB5", 1.0)


def block(a, p, size, turn, tip=28.0, fill="#FFFFFF", line="#7C8797"):
    """A small box with three sides to see. `size` has its three lengths."""
    w, d, h = (0.5 * v for v in size)
    g, t = math.radians(turn % 90), math.radians(tip)

    def flat(x, y, z):
        u, v = x * math.cos(g) - y * math.sin(g), x * math.sin(g) + y * math.cos(g)
        return p[0] + u, p[1] + v * math.sin(t) + z * math.cos(t)

    light, dark = _shade(fill, 0.93), _shade(fill, 0.82)
    a.shape([flat(-w, -d, -h), flat(w, -d, -h), flat(w, -d, h), flat(-w, -d, h)], light, line, 1.0)
    a.shape([flat(-w, -d, -h), flat(-w, d, -h), flat(-w, d, h), flat(-w, -d, h)], dark, line, 1.0)
    a.shape([flat(-w, -d, h), flat(w, -d, h), flat(w, d, h), flat(-w, d, h)], fill, line, 1.0)


def _shade(col, k):
    return "#" + "".join(f"{round(int(col[i:i + 2], 16) * k):02X}" for i in (1, 3, 5))


STONES = ("#E8CB92", "#D9A866", "#C98B52", "#F3E3C0", "#B8AFA2", "#A9764A", "#EADFCB")


def pebble(a, p, r, seed=1, fill=None):
    """A round stone, not quite an oval."""
    rng = random.Random(seed)
    t0 = rng.uniform(0, 6.3)
    k = 0.72 + 0.2 * rng.random()
    pts = [(r * math.cos(t) * rng.uniform(0.88, 1.08), k * r * math.sin(t) * rng.uniform(0.88, 1.08)) for t in np.linspace(0, 2 * math.pi, 8, endpoint=False)]
    q = [(p[0] + x * math.cos(t0) - y * math.sin(t0), p[1] + x * math.sin(t0) + y * math.cos(t0)) for x, y in pts]
    a.shape(spline(q), fill or STONES[seed % len(STONES)], "#5E4526", 1.1)
    a.stroke([(p[0] - 0.4 * r, p[1] + 0.25 * r), (p[0] - 0.1 * r, p[1] + 0.42 * r)], "#FFFFFF", 1.6, soft=False)


def view(c, p, r, what, n=9, size=0.5, seed=3, back="#4A4F5C"):
    """What a hand lens shows of sand, salt or sugar on dark paper, in the circle of radius r round p. Draw the lens after it."""
    a = Art(c, p)
    a.shape(oval((0, 0), r, r, n=80), back, None)
    rng = random.Random(seed)
    put = []
    for _ in range(60):                                                          # the fullest of sixty tries
        row = []
        for _ in range(300):
            t, d = rng.uniform(0, 6.3), (r - 0.64 * size) * math.sqrt(rng.random())
            q = (d * math.cos(t), d * math.sin(t))
            if len(row) < n and all(math.hypot(q[0] - o[0], q[1] - o[1]) > 1.12 * size for o in row):
                row.append(q)
        put = max(put, row, key=len)
    for i, q in enumerate(sorted(put, key=lambda v: -v[1])):
        if what == "sand":
            pebble(a, q, 0.5 * size * rng.uniform(0.85, 1.12), seed=seed * 7 + i)
        elif what == "salt":
            e = 0.68 * size * rng.uniform(0.92, 1.05)
            block(a, q, (e, e, e), rng.uniform(20, 70))
        else:
            e = 0.62 * size
            block(a, q, (e * rng.uniform(0.7, 1.35), e * rng.uniform(0.7, 1.0), e * rng.uniform(0.6, 1.25)), rng.uniform(15, 75), fill="#FFEBC8", line="#A5835A")
    return a


def arm(c, b, far, near, who="grandfather"):
    """An arm that comes from outside of the picture b, with the hand at `near`."""
    x0, y0, x1, y1 = b
    v, k = PEOPLE[who], 1.0 if who != "grandfather" else 1.2
    f, n = np.asarray(far, float), np.asarray(near, float)
    a = Art(c)
    for end, w0, w1, col in ((n, 0.42, 0.36, v["skin"]), (n + 0.3 * (f - n), 0.66, 0.6, v["top"])):
        a.shape(np.clip(tube([f, end], w0 * k, w1 * k), (x0 + 0.03, y0 + 0.03), (x1 - 0.03, y1 - 0.03)), col, INK, 1.2)
    a.dot(n, 0.27 * k, v["skin"], INK, 1.1)


__all__ = ["HEAPS", "HONEY", "HONEY_EDGE", "INK", "SLOPE", "arm", "block", "dots", "heap", "honey", "jar", "jug_of", "page", "pebble", "plate", "pool", "stream", "tray", "view"]
