"""P8, Chapter 13: the opening, the three views of a jelly, drops in a crowd, and three pastes in a problem."""

from _p8_12 import (BACK, BLUE, COAT, FILL, FULL, MAIN, MARK, OIL, OILEDGE, ORANGE, RED, WATER, Paper, arrow, bubble, cells, centre, clip, dot, figure, math, page, polar, random, says, scatter, smooth, tint, tumbler,
                    words)

SEA = tint(WATER, 0.75)
JELLY = "#EBD9A4"
CREAM = "#F6E7A8"
GLASS = "#57606B"


def threads(c, box, spots, hands, seed, width=1.2, knot=0.055):
    """A net: each spot holds its nearest neighbours by a loose thread."""
    x0, y0, x1, y1 = box
    rnd = random.Random(seed)
    links = {tuple(sorted((i, j))) for i, p in enumerate(spots) for j in sorted(range(len(spots)), key=lambda j, p=p: math.dist(p, spots[j]))[1:hands + 1]}
    for i, j in sorted(links):
        p, q = spots[i], spots[j]
        a, far = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) + 90, math.dist(p, q)
        mid = [polar((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t), a, rnd.uniform(-0.16, 0.16) * far) for t in (0.3, 0.7)]
        mid = [(min(max(u, x0 + 0.04), x1 - 0.04), min(max(v, y0 + 0.04), y1 - 0.04)) for u, v in mid]
        c.path(smooth([p, *mid, q], 8), color=COAT, width=width, layer=MAIN)
    for p in spots:
        c.circle(p, knot, color=COAT, fill=COAT, width=0.5, layer=MARK)


@figure("p8-13-opening-spoon", size=(FULL, 3.1), kind="drawing",
        alt="Left, two tilted glasses, one with yellow oil and one with blue water. In both the surface stays level, and the liquid has run to the low side. Right, a bowl with a pale yellow heap. A spoon stands upright in it.")
def spoon(c):
    page(c, FULL, 3.1)
    for x, fill, edge, t in ((2.0, OIL, OILEDGE, "oil runs"), (5.6, SEA, WATER, "water runs")):
        w, h, a = 1.9, 4.0, math.radians(-28)

        def turn(u, v, x=x, a=a):
            return x + u * math.cos(a) - v * math.sin(a) - 0.75, 1.9 + u * math.sin(a) + v * math.cos(a)
        inside = [turn(-w / 2, 0), turn(w / 2, 0), turn(w / 2, h), turn(-w / 2, h)]
        level = 3.9
        wet = clip(inside, 0, 1, level)
        c.path(wet, closed=True, color=None, fill=fill, layer=BACK)
        flat = sorted(p for p in wet if abs(p[1] - level) < 1e-6)
        c.segment(flat[0], flat[-1], color=edge, width=1.2)
        c.path([turn(-w / 2, h), turn(-w / 2, 0), turn(w / 2, 0), turn(w / 2, h)], color=GLASS, width=1.6, layer=MARK)
        words(c, x, 0.45, t)
    arrow(c, (8.0, 3.6), (8.95, 3.6), ORANGE, 1.8)
    words(c, 8.45, 4.05, "beat", size="small")
    # the bowl
    x, y, r = 11.2, 3.7, 1.95
    bowl = [(x + r * math.cos(math.radians(t)), y + 2.2 * math.sin(math.radians(t))) for t in range(180, 361, 6)]
    heap = [(x + r * u, y + 0.75 * (1 - u * u) + 0.10 * math.sin(9 * u) * (1 - u * u)) for u in [1 - k / 20 for k in range(41)]]
    c.path([(x - 0.08, y + 0.2), (x - 0.13, 7.2), (x + 0.23, 7.2), (x + 0.18, y + 0.2)], closed=True, color=GLASS, width=1.0, fill="#D5DADF", layer=BACK)
    c.path([*bowl, *heap], closed=True, color="#C9A93A", width=0.9, fill=CREAM, layer=BACK)
    c.path(bowl, color=GLASS, width=1.8, layer=MARK)
    c.path([(x - 0.7, 1.42), (x + 0.7, 1.42)], color=GLASS, width=2.4, layer=MARK)
    words(c, x + 0.05, 0.45, "together they stand")


@figure("p8-13-three-views-jelly", size=(FULL, 2.8), kind="three-views",
        alt="Three pictures. Left, a cup of yellow jelly upside down; the jelly stays in it. Middle, a piece of the jelly: green threads tied in a net, water in all gaps. Right, a graph with both scales in steps of ten: the stiffness rises from 2.5 Pa at "
            "1 percent to 830 Pa at 5 percent of gelatine.")
def views(c):
    page(c, FULL, 2.8)
    for x, t in ((1.9, "what one sees"), (6.2, "a net and water"), (11.2, "what the numbers say")):
        words(c, x, 6.75, t, size="small")
    # the cup, turned over
    x, y = 1.9, 1.3
    c.path([(x - 1.3, y + 1.0), (x + 1.3, y + 1.0), (x + 0.95, y + 4.2), (x - 0.95, y + 4.2)], closed=True, color=None, fill=JELLY, layer=BACK)
    c.segment((x - 1.3, y + 1.0), (x + 1.3, y + 1.0), color="#A9853B", width=1.4)
    c.path([(x - 1.4, y), (x - 0.95, y + 4.2), (x + 0.95, y + 4.2), (x + 1.4, y)], color=GLASS, width=1.6, layer=MARK)
    words(c, x, 0.55, "97 parts are water", size="small", colour="mutedtext")
    c.path([(2.2, 3.6), (2.5, 3.6), (2.5, 3.9), (2.2, 3.9)], closed=True, color=ORANGE, width=1.4, layer=MARK)
    box = (4.35, 1.1, 8.05, 6.1)
    c.path([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], closed=True, color=ORANGE, width=1.0, fill=SEA, layer=BACK)
    for p, q in (((2.5, 3.9), (box[0], box[3])), ((2.5, 3.6), (box[0], box[1]))):
        c.segment(p, q, color=ORANGE, width=0.8, dash="dashed")
    inner = scatter(random.Random(8), 38, (box[0] + 0.25, box[1] + 0.25, box[2] - 0.25, box[3] - 0.25), 0.55, 9000)
    side = [(s, v) for s in (box[0], box[2]) for v in (1.8, 2.8, 3.9, 5.2)] + [(u, s) for s in (box[1], box[3]) for u in (5.2, 6.2, 7.2)]
    threads(c, box, inner + side, 3, 5)
    q = Paper(c, (10.0, 13.0), (1.55, 5.9), (0.8, 8), (1, 1000), xlog=True, ylog=True)
    q.left([1, 10, 100, 1000], "stiffness, in Pa", grid=True)
    q.bottom([1, 2, 5], "gelatine, in percent")
    pts = ((1, 2.5), (3, 210), (5, 830))
    c.path([q.at(*p) for p in pts], color=ORANGE, width=1.6)
    for p in pts:
        dot(c, q.at(*p), "dot", ORANGE, 0.12)


def crowd_of(share, seed, side):
    """Rooms round the drops in a square, and the drops in them, so that the drops fill the given share of the square. The wall is found by halving."""
    box = (0.0, 0.0, side, side)
    rooms = cells(scatter(random.Random(seed), 60, (0.1, 0.1, side - 0.1, side - 0.1), 0.45, 9000), box, 6)
    lo, hi = 0.0, 0.4
    for _ in range(40):
        wall = (lo + hi) / 2
        drops = [bubble(p, wall, 0.05) for p in rooms]
        full = sum(centre(d)[2] for d in drops if d) / side**2
        lo, hi = (wall, hi) if full > share else (lo, wall)
    assert abs(full - share) < 0.01
    return drops


@figure("p8-13-drops-in-a-crowd", size=(FULL, 2.8), kind="particles",
        alt="Three squares with yellow drops in blue water. Left, single round drops far apart. Middle, round drops that touch their neighbours. Right, drops pressed to boxes with flat sides and thin walls of water between them.")
def crowd(c):
    page(c, FULL, 2.8)
    s, y = 3.8, 1.75
    for k, (t, u) in enumerate((("apart", "it runs"), ("they touch", "the border"), ("pressed flat", "it stands"))):
        x = 0.35 + 4.5 * k
        c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color=WATER, width=0.9, fill=SEA, layer=BACK)
        if k == 0:
            for p in scatter(random.Random(5), 20, (0.33, 0.33, s - 0.33, s - 0.33), 0.7, 9000):
                c.circle((x + p[0], y + p[1]), 0.24, color=OILEDGE, width=0.8, fill=OIL)
        elif k == 1:
            r = 0.27
            n, step = 7, 2 * r
            left = (s - (n - 1) * step) / 2
            for j in range(8):
                for i in range(n - j % 2):
                    p = (left + step * (i + 0.5 * (j % 2)), 0.27 + j * step * math.sqrt(3) / 2)
                    if p[1] < s - 0.2:
                        c.circle((x + p[0], y + p[1]), r, color=OILEDGE, width=0.8, fill=OIL)
        else:
            for d in crowd_of(0.85, 3, s):
                c.path([(x + a, y + b) for a, b in d], closed=True, color=OILEDGE, width=0.8, fill=OIL, layer=FILL)
        words(c, x + s / 2, 1.2, t)
        words(c, x + s / 2, 0.65, u, colour="mutedtext")
    says(c, 13.35, 6.65, "our drawing in one plane")


@figure("p8-13-problem-three-pastes", size=(FULL, 2.9), kind="graph",
        alt="A graph with both scales in steps of ten: stress in pascal against shear rate from 0.1 to 100 per second. A is a steep straight line from 1 to 1000 Pa. C is a flatter straight line from 2.5 to 80 Pa. B is a curve that is nearly level at 22 Pa on "
            "the left and rises to 70 Pa on the right.")
def pastes(c):
    page(c, FULL, 2.9)
    p = Paper(c, (1.8, 12.4), (1.25, 6.4), (0.1, 100), (1, 1000), xlog=True, ylog=True)
    p.left([1, 10, 100, 1000], "stress, in Pa", grid=True)
    p.bottom([0.1, 1, 10, 100], "shear rate, in 1/s", grid=True)
    for f, k, name, table, mark in ((lambda g: 10 * g, "ink", "A", (1.0, 10, 100, 1000), "dot"), (lambda g: 20 + 5 * g**0.5, RED, "B", (21.6, 25.0, 35.8, 70.0), "ring"), (lambda g: 8 * g**0.5, BLUE, "C", (2.5, 8.0, 25.3, 80.0), "square")):
        for g, v in zip((0.1, 1, 10, 100), table, strict=True):
            assert abs(f(g) - v) < 0.06
        c.path([p.at(10 ** (-1 + 3 * i / 60), f(10 ** (-1 + 3 * i / 60))) for i in range(61)], color=k, width=1.4)
        for g, v in zip((0.1, 1, 10, 100), table, strict=True):
            dot(c, p.at(g, v), mark, k, 0.11)
        at = {"A": (22, 420), "B": (0.3, 33), "C": (0.24, 6.4)}[name]
        words(c, *p.at(*at), name, colour=k)
    says(c, 13.35, 6.95, "invented")
