"""P8, Chapter 9: a cut through a sponge of oil and water. The pattern is a sum of waves with random directions in space, cut by a plane."""

from _p8_09 import BACK, EDGE, FULL, HEAD, OIL, OILEDGE, WATER, figure, math, page, random, rect, tint, words

X0, Y0, X1, Y1 = 0.2, 0.2, 9.4, 6.4
STEP = 0.1


def field(seed=4, waves=70, k=4.6):
    rnd = random.Random(seed)
    parts = []
    for _ in range(waves):
        z = rnd.uniform(-1, 1)
        a, s = rnd.uniform(0, 2 * math.pi), math.sqrt(1 - z * z)
        parts.append((k * s * math.cos(a), k * s * math.sin(a), rnd.uniform(0, 2 * math.pi)))
    return lambda x, y: sum(math.cos(p * x + q * y + f) for p, q, f in parts) / math.sqrt(waves)


def loops(f):
    """Closed lines on which f is zero. Outside of the frame f counts as negative, so that each line closes."""
    nx, ny = round((X1 - X0) / STEP), round((Y1 - Y0) / STEP)
    v = {(i, j): f(X0 + i * STEP, Y0 + j * STEP) if 0 <= i <= nx and 0 <= j <= ny else -1e-6 for i in range(-1, nx + 2) for j in range(-1, ny + 2)}

    def cut(p, q):
        t = v[p] / (v[p] - v[q])
        return round(X0 + STEP * (p[0] + t * (q[0] - p[0])), 6), round(Y0 + STEP * (p[1] + t * (q[1] - p[1])), 6)

    go = {}
    for i in range(-1, nx + 1):
        for j in range(-1, ny + 1):
            ring = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            out, into = [], []
            for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
                if v[p] > 0 >= v[q]:
                    out.append(cut(p, q))
                elif v[p] <= 0 < v[q]:
                    into.append(cut(p, q))
            for a, b in zip(out, into if len(out) < 2 else into[1:] + into[:1], strict=True):
                go[a] = b
    lines = []
    while go:
        a, b = go.popitem()
        line = [a, b]
        while line[-1] in go:
            line.append(go.pop(line[-1]))
        lines.append(line)
    return lines


def area(p):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1], strict=True)) / 2


@figure("p8-09-sponge-of-two-liquids", size=(FULL, 2.6), kind="particles",
        alt="A cut through a sponge. Yellow and blue regions of about equal width wind through each other, some of them islands. A red film lies between them "
            "everywhere. No region is a round drop.")
def sponge(c):
    page(c, FULL, 2.6)
    f = field()
    c.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], closed=True, color=None, fill=tint(WATER, 0.62), layer=BACK)
    lines = sorted(loops(f), key=lambda p: -abs(area(p)))
    sign = [1 if area(p) > 0 else -1 for p in lines]
    first = sign[0]
    for p, s in zip(lines, sign, strict=True):
        inside = [(min(max(x, X0), X1), min(max(y, Y0), Y1)) for x, y in p]
        c.path(inside, closed=True, color=None, fill=tint(OIL, 0.35) if s == first else tint(WATER, 0.62), layer=BACK)
    for p in lines:
        part = []
        for q in [*p, p[0]]:
            if X0 + 0.005 < q[0] < X1 - 0.005 and Y0 + 0.005 < q[1] < Y1 - 0.005:
                part.append(q)
            else:
                if len(part) > 1:
                    c.path(part, color=HEAD, width=2.0)
                part = []
        if len(part) > 1:
            c.path(part, color=HEAD, width=2.0)
    rect(c, X0, Y0, X1, Y1, "ink", 1.0)
    for y, ink, t in ((5.4, tint(OIL, 0.35), "oil"), (4.5, tint(WATER, 0.62), "water")):
        rect(c, 9.95, y - 0.22, 10.55, y + 0.22, "ink", 0.8, ink)
        words(c, 10.75, y, t, pos="right", colour=OILEDGE if t == "oil" else EDGE)
    c.segment((9.95, 3.6), (10.55, 3.6), color=HEAD, width=2.4)
    words(c, 10.75, 3.6, "the film", pos="right", colour=HEAD)
    words(c, 9.95, 2.0, ["In this cut you see", "islands. In space each", "liquid is one piece."], pos="right")
    words(c, 9.95, 0.55, "invented pattern", pos="right", colour="mutedtext")
