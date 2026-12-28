"""E3, Chapter 2: chains of starch and of pectin. The pair of strands, the branched chain, the layers of a grain, chains that lose and find their order, and the two gels of pectin."""

from _e3_02 import (
    BACK,
    CENTRE,
    DOWN,
    FULL,
    GREY,
    INK,
    SUGAR,
    UP,
    WATER,
    card,
    drop,
    figure,
    head,
    hexagon,
    math,
    np,
    page,
    rect,
    tint,
    words,
)

PALE = tint(SUGAR, 0.5)
CORD = "#7C3A06"


def turn(p, angle, o=(0.0, 0.0)):
    a = math.radians(angle)
    x, y = p[0], p[1]
    return (o[0] + x * math.cos(a) - y * math.sin(a), o[1] + x * math.sin(a) + y * math.cos(a))


def helix(c, x, y, length, angle=0.0, r=0.12, pitch=0.62, width=1.6, colours=(DOWN, CORD), start=0.0):
    """Two strands round each other, as an idea: two waves, and where they cross one lies above the other. (x, y) is the middle."""
    n = max(24, int(length / 0.03))
    s = np.linspace(-length / 2, length / 2, n + 1)
    phase = 2 * math.pi * s / pitch + start
    runs = {0: [], 1: []}
    for k, sign in ((0, 1), (1, -1)):
        runs[k] = [turn((float(a), float(sign * r * math.sin(f))), angle, (x, y)) for a, f in zip(s, phase, strict=True)]
    front = np.cos(phase) > 0
    for pieces in (False, True):                                            # first the strand that lies behind, then the one in front
        for k in (0, 1):
            mine = front if k == 0 else ~front
            j = 0
            while j < n:
                if bool(mine[j]) == pieces:
                    e = j
                    while e < n and bool(mine[e]) == pieces:
                        e += 1
                    path = runs[k][j:e + 1]
                    if pieces:
                        c.path(path, color="white", width=width + 1.6)
                    c.path(path, color=colours[k], width=width)
                    j = e
                else:
                    j += 1


def wander(x, y, length, seed, angle=0.0, wild=0.28, n=90):
    """A loose chain, as an idea: a path with bends that depend on the seed only."""
    g = np.random.default_rng(seed)
    a, f = g.uniform(0.4, 1.0, 4), g.uniform(0, 2 * math.pi, 8)
    t = np.linspace(0, 1, n)
    px = length * (t - 0.5) + wild * 0.32 * sum(a[k] * np.sin(2 * math.pi * (k + 1) * t + f[k]) for k in range(4))
    py = wild * sum(a[3 - k] * np.sin(2 * math.pi * (k + 1) * t + f[k + 4]) for k in range(4))
    return [turn((float(u), float(v)), angle, (x, y)) for u, v in zip(px, py, strict=True)]


def loose(c, x, y, length, seed, angle=0.0, wild=0.28, color=DOWN, width=1.6):
    c.path(wander(x, y, length, seed, angle, wild), color=color, width=width)


@figure("e3-02-helix-of-amylose", size=(FULL, 2.1), kind="molecule-3d",
        alt="A double helix of starch from the side. Two strands of balls, one ochre and one dark brown, wind round each other. Each ball is one unit of glucose. "
            "A bracket marks one turn of the ochre strand, 2.1 nanometres and six balls. Another bracket marks the width, about one nanometre.")
def double_helix(c):
    page(c, FULL, 2.1)
    k = 1.95                                                                 # cm for one nanometre
    x0, y0, r = 1.2, 3.3, 0.36 * k
    pitch = 2.1 * k
    balls = []
    for strand in (0, 1):
        for j in range(16):
            f = 2 * math.pi * j / 6 + (math.pi if strand else 0)
            balls.append((math.cos(f), x0 + pitch * j / 6, y0 + r * math.sin(f), strand, j))
    at = {(b[3], b[4]): b for b in balls}
    bonds = [((at[s, j][0] + at[s, j + 1][0]) / 2, at[s, j], at[s, j + 1], s) for s in (0, 1) for j in range(15)]
    things = [(z, "bond", (p, q, s)) for z, p, q, s in bonds] + [(b[0] + 0.01, "ball", b) for b in balls]
    for z, what, thing in sorted(things, key=lambda t: t[0]):
        far = (1 - z) / 2
        if what == "bond":
            p, q, s = thing
            a, b = np.array(p[1:3]), np.array(q[1:3])
            v = 0.22 * (b - a) / np.linalg.norm(b - a)
            c.segment(a + v, b - v, color=tint((DOWN, CORD)[s], 0.55 * far), width=3.4)
        else:
            _, x, y, s, _ = thing
            c.circle((x, y), 0.27 - 0.05 * far, color="white", fill=tint((DOWN, CORD)[s], 0.6 * far), width=0.8)
    a, b = at[0, 7], at[0, 13]
    for u in (a, b):
        c.segment((u[1], 4.6), (u[1], u[2] + 0.35), color=GREY, width=0.6, dash="dashed", layer=BACK)
    c.arrow((a[1], 4.6), (b[1], 4.6), color=INK, width=1.0)
    c.arrow((b[1], 4.6), (a[1], 4.6), color=INK, width=1.0)
    words(c, (a[1] + b[1]) / 2, 5.0, "one turn of one strand: 2.1 nm, 6 units")
    x = 12.0
    for h in (y0 - 0.525 * k, y0 + 0.525 * k):
        c.segment((11.4, h), (x + 0.12, h), color=GREY, width=0.6, dash="dashed")
    c.arrow((x, y0 - 0.525 * k), (x, y0 + 0.525 * k), color=INK, width=1.0)
    c.arrow((x, y0 + 0.525 * k), (x, y0 - 0.525 * k), color=INK, width=1.0)
    words(c, x + 0.15, y0, "1.05 nm", "right")
    c.segment((x0, 1.55), (x0 + k, 1.55), color=INK, width=2.4)
    words(c, x0 + k / 2, 1.12, "1 nm")
    c.circle((5.2, 1.4), 0.24, color="white", fill=DOWN, width=0.8)
    words(c, 5.6, 1.4, "one unit of glucose", "right")
    words(c, 5.6, 0.75, "two strands, wound the same way", "right", GREY)


@figure("e3-02-tree-of-amylopectin", size=(FULL, 3.3), kind="structure",
        alt="A branched chain that grows from left to right. It starts as one line and splits at violet points. Behind each group of points the branches lie side by side in pairs, and each pair winds to a short "
            "double helix. The groups of helices stand in three columns. A bracket from one column to the next says 9 to 10 nanometres.")
def tree(c):
    page(c, FULL, 3.3)
    x0, step, gap = 1.6, 3.85, 0.415
    rows = {0: [0.0]}
    mid = 3.75
    for col, (n, spread) in enumerate(((2, 1.7), (4, 0.95), (8, gap * 2))):
        a = x0 + step * col                                                   # the zone of the branches begins here
        rect(c, a + 0.95, 0.35, a + step - 0.35, 7.2, tint(SUGAR, 0.9), layer=BACK)
        ys = [mid + (k - (n - 1) / 2) * spread * (1.0 if n > 2 else 2) for k in range(n)]
        if col == 0:
            c.path([(0.35, mid), (a, mid)], color=DOWN, width=1.8)
            feeds = [mid]
        else:
            feeds = last
        per = n // len(feeds)
        new = []
        for i, f in enumerate(feeds):
            for y in ys[i * per:(i + 1) * per]:
                for s in (-1, 1):
                    root = (a + 0.1 + 0.28 * (0 if s < 0 else 1), f + (y - f) * (0.0 if s < 0 else 0.35))
                    c.path([(a, f), root, (a + 0.85, y + 0.09 * s), (a + 1.0, y + 0.09 * s)], color=DOWN if s > 0 else CORD, width=1.4)
                    c.point(root, color=UP, r=2.0)
                new.append(y)
        for y in new:
            helix(c, a + 2.2, y, 2.4, r=0.11, pitch=0.62, width=1.5)
        for y in new:
            if col < 2:
                c.path([(a + 3.4, y), (a + step, y)], color=DOWN, width=1.4)
        last = new
    words(c, 0.3, mid + 0.42, "start", "right", GREY)
    b = x0 + step + 0.95
    for u in (b, b + step):
        c.segment((u, 7.2), (u, 7.62), color=GREY, width=0.8)
    c.arrow((b, 7.5), (b + step, 7.5), color=INK, width=1.0)
    c.arrow((b + step, 7.5), (b, 7.5), color=INK, width=1.0)
    words(c, b + step / 2, 7.88, "9 to 10 nm")
    c.point((0.45, 7.75), color=UP, r=2.6)
    words(c, 0.7, 7.75, "a branch: link to carbon 6", "right", UP)


@figure("e3-02-rings-in-a-grain", size=(FULL, 2.3), kind="particles",
        alt="Three pictures, each a larger view of a part of the one before. Left a round grain of starch, 15 micrometres wide, with rings like a tree. Middle one ring, 400 nanometres thick, "
            "made of thin layers. Right three of these layers, each 9 to 10 nanometres, with short double helices side by side and loose chain between the layers.")
def rings(c):
    page(c, FULL, 2.3)
    x, y, r = 2.15, 3.55, 1.95
    for k in range(9, 0, -1):
        c.circle((x + 0.25 * (1 - k / 9), y), r * k / 9, color=SUGAR, fill=tint(SUGAR, 0.72 if k % 2 else 0.9), width=0.7)
    rect(c, x + 1.62, y - 0.17, x + 1.97, y + 0.17, "white", INK, 1.0)
    words(c, x, 1.05, "a grain")
    words(c, x, 0.5, r"15 µm across", color=GREY)
    a0, a1, b0, b1 = 5.2, 8.0, 1.6, 5.5
    n = 13
    for k in range(n):
        u = a0 + (a1 - a0) * k / n
        rect(c, u, b0, u + (a1 - a0) / n * 0.62, b1, tint(SUGAR, 0.45), None)
    rect(c, a0, b0, a1, b1, None, INK, 1.0)
    for p, q in (((x + 1.97, y + 0.17), (a0, b1)), ((x + 1.97, y - 0.17), (a0, b0))):
        c.segment(p, q, color=GREY, width=0.7, dash="dashed")
    words(c, 6.6, 1.05, "one ring: thin layers")
    words(c, 6.6, 0.5, "about 400 nm thick", color=GREY)
    d0, d1 = 9.35, 13.25
    rect(c, d0, b0, d1, b1, None, INK, 1.0)
    rect(c, a1 - 0.62, 3.3, a1 - 0.2, 3.72, "white", INK, 1.0)
    for p, q in (((a1 - 0.2, 3.72), (d0, b1)), ((a1 - 0.2, 3.3), (d0, b0))):
        c.segment(p, q, color=GREY, width=0.7, dash="dashed")
    step = (d1 - d0) / 3
    for k in range(3):
        u = d0 + step * k
        rect(c, u + 0.32, b0 + 0.02, u + step - 0.03, b1 - 0.02, tint(SUGAR, 0.85), None, layer=BACK)
        for j in range(8):
            h = b0 + 0.3 + 0.472 * j
            helix(c, u + 0.32 + 0.47, h, 0.92, r=0.1, pitch=0.5, width=1.3, start=0.7 * j)
            g = np.random.default_rng(10 * k + j)
            e = float(g.uniform(-0.12, 0.12))
            c.path([(u + 0.03, h + e), (u + 0.16, h - e), (u + 0.33, h)], color=DOWN, width=1.1)
    words(c, 11.3, 1.05, "three layers with helices")
    words(c, 11.3, 0.5, "each 9 to 10 nm", color=GREY)


@figure("e3-02-chains-come-back", size=(FULL, 2.7), kind="particles",
        alt="Three pictures from left to right. In the raw grain all chains lie side by side as short double helices. In hot water the chains are loose and drops of water lie between them. "
            "After cooling and a day of waiting, some chains lie side by side again and a drop of water stands outside.")
def back_again(c):
    page(c, FULL, 2.7)
    for k, (title, below, under) in enumerate((("raw grain", "chains in order", "20 °C, dry"), ("hot in water", "chains loose, water between", "above 70 °C"),
                                               ("cool, after a day", "part of the order is back", "4 °C to 25 °C"))):
        x = 0.05 + 4.65 * k
        card(c, x, 1.55, x + 4.05, 6.0, "light")
        head(c, x + 2.025, 6.42, title, SUGAR)
        words(c, x + 2.025, 1.1, below)
        words(c, x + 2.025, 0.55, under, color=GREY)
        if k == 0:
            for j in range(7):
                for i in range(2):
                    helix(c, x + 1.05 + 1.95 * i, 1.95 + 0.6 * j, 1.75, r=0.13, start=0.6 * j)
        elif k == 1:
            for j, (u, v, w, turned) in enumerate(((1.4, 5.3, 2.0, 10), (3.0, 4.75, 1.8, -50), (1.2, 4.2, 1.7, -20), (2.4, 3.5, 2.2, 25), (1.1, 2.9, 1.5, 60), (2.9, 2.35, 2.0, -12), (1.55, 2.15, 1.7, 15))):
                loose(c, x + u, v, w, 20 + j, turned, 0.14, DOWN if j % 2 else CORD)
            for u, v in ((0.45, 5.1), (2.35, 5.45), (3.85, 5.4), (2.15, 4.35), (3.8, 3.7), (0.4, 3.45), (3.55, 2.95), (2.15, 2.65), (0.45, 1.95), (3.85, 1.9), (3.1, 4.0)):
                drop(c, x + u, v, 0.1)
        else:
            for u, v, w, turned in ((1.2, 5.0, 1.7, 8), (1.25, 4.6, 1.7, 8), (1.3, 4.2, 1.7, 8), (2.9, 2.75, 1.7, -14), (2.8, 2.35, 1.7, -14)):
                helix(c, x + u, v, w, turned, 0.12)
            for j, (u, v, w, turned) in enumerate(((3.0, 5.2, 1.7, -35), (3.1, 4.0, 1.7, 30), (1.25, 3.2, 1.8, 12), (1.1, 2.3, 1.4, -30))):
                loose(c, x + u, v, w, 40 + j, turned, 0.13, DOWN if j % 2 else CORD)
            for u, v in ((3.85, 4.65), (2.3, 3.65), (0.4, 3.6), (3.9, 3.45), (2.1, 5.5), (0.4, 1.95)):
                drop(c, x + u, v, 0.1)
        if k < 2:
            c.arrow((x + 4.12, 3.75), (x + 4.58, 3.75), color=INK, width=1.6)


@figure("e3-02-why-warm-bread-is-soft", size=(FULL, 2.7), kind="particles",
        alt="Three pictures of the starch in the wall of a pore of bread. Left, cold bread after a day: pairs of helices tie the chains together, and the bread is firm. "
            "Middle, bread at 60 degrees: the pairs are apart, and the bread is soft. Right, cool again: the chains are loose at first, and pairs come back within a day.")
def warm(c):
    page(c, FULL, 2.7)
    knots = ((1.25, 4.6, 20), (2.95, 4.75, -25), (2.1, 3.55, 5), (1.15, 2.55, -20), (3.05, 2.5, 25))
    for k, (title, below, under) in enumerate((("a day in the fridge", "knots of chains: firm", "4 °C"), ("warmed", "the knots melt: soft", "about 60 °C"),
                                               ("cool again", "soft now, firm by tomorrow", "20 °C"))):
        x = 0.05 + 4.65 * k
        card(c, x, 1.55, x + 4.05, 5.75, "light", tint("#B91C1C", 0.94) if k == 1 else "white")
        head(c, x + 2.025, 6.2, title, SUGAR)
        words(c, x + 2.025, 1.1, below)
        words(c, x + 2.025, 0.55, under, color=GREY)
        links = ((0, 1), (0, 2), (1, 2), (2, 3), (2, 4), (3, 4), (0, 3), (1, 4))
        for a, b in links:
            p, q = np.array(knots[a][:2]), np.array(knots[b][:2])
            m, v = (p + q) / 2, q - p
            ang = math.degrees(math.atan2(v[1], v[0]))
            path = wander(x + m[0], m[1], float(np.linalg.norm(v)), 60 + a * 5 + b + (0 if k == 0 else 7), ang, 0.05 if k == 0 else 0.11)
            c.path(path, color=DOWN if (a + b) % 2 else CORD, width=1.4)
        for j, (u, v, ang) in enumerate(knots):
            if k == 0 or (k == 2 and j == 2):
                for s in (-1, 0, 1):
                    o = turn((0, 0.24 * s), ang, (x + u, v))
                    helix(c, o[0], o[1], 1.0 if k == 0 else 0.6, ang, 0.09, 0.46, 1.4)
            else:
                for s in (0, 1):
                    loose(c, x + u, v, 1.0, 80 + 3 * j + s, ang + 50 * s, 0.12, DOWN if s else CORD, 1.4)
        if k < 2:
            c.arrow((x + 4.12, 3.65), (x + 4.58, 3.65), color=INK, width=1.6)


def pectin(c, x, y, n, groups, size=0.27, tilt=0.0):
    """A chain of pectin: rings of galacturonic acid in a row, each with a group. groups has one letter for each ring: m methyl ester, h acid with its H, - acid without it."""
    at = []
    for k in range(n):
        o = turn((k * size * 2.45, 0.05 * (1 if k % 2 else -1)), tilt, (x, y))
        at.append(o)
    c.path(at, color=CENTRE, width=1.6)
    for o in at:
        hexagon(c, *o, size, CENTRE, tint(CENTRE, 0.75))
    tips = []
    for k, (o, g) in enumerate(zip(at, groups, strict=True)):
        s = 1 if k % 2 else -1
        q = (o[0], o[1] + s * (size + 0.3))
        c.segment((o[0], o[1] + s * size), q, color=INK, width=1.0)
        if g == "m":
            c.circle(q, 0.13, color=GREY, fill="#E5E7EB", width=0.9)
        elif g == "h":
            c.circle(q, 0.13, color=GREY, fill="white", width=0.9)
        else:
            c.circle(q, 0.15, color="#B91C1C", fill="white", width=1.0)
            c.segment((q[0] - 0.08, q[1]), (q[0] + 0.08, q[1]), color="#B91C1C", width=1.2)
        tips.append(q)
    return at, tips


@figure("e3-02-pectin-with-acid-and-sugar", size=(FULL, 3.1), kind="particles",
        alt="Two pictures. Left, fruit juice: two chains of green rings far apart, many of their side groups carry a minus sign, and drops of water lie all round. Right, after acid and much sugar: "
            "the minus signs are gone, the two chains touch, dotted lines join them, and the water lies round ochre hexagons of sugar.")
def with_acid(c):
    page(c, FULL, 3.1)
    card(c, 0.1, 1.2, 6.15, 7.2, "light")
    card(c, 7.3, 1.2, 13.35, 7.2, "light")
    c.arrow((6.3, 4.4), (7.15, 4.4), color=INK, width=1.6)
    head(c, 3.1, 7.55, "fruit in water")
    head(c, 10.3, 7.55, "with acid and much sugar")
    pectin(c, 1.0, 5.75, 7, "m-m-mm-", tilt=4)
    pectin(c, 1.1, 2.55, 7, "-mm-m-m", tilt=-3)
    g = [(0.5, 6.7), (1.9, 6.8), (3.4, 6.85), (4.6, 5.15), (0.6, 4.6), (1.6, 4.35), (2.6, 4.55), (3.5, 4.0), (4.5, 4.35), (5.5, 4.55), (5.6, 3.5), (2.4, 3.65), (0.6, 3.4), (1.6, 1.55), (3.2, 1.5), (4.6, 1.45), (5.75, 2.4), (5.75, 1.55), (5.6, 6.9)]
    for u, v in g:
        drop(c, u, v - 0.05, 0.11)
    _, t1 = pectin(c, 8.2, 4.85, 7, "mhmhmmh")
    _, t2 = pectin(c, 8.2 + 0.0, 3.55, 7, "hmmhmhm")
    for k in range(0, 7, 2):
        a, b = t1[k], (t2[k][0], 3.55 + 0.05 * -1 + 0.27)
        c.segment((a[0], a[1] - 0.14), b, color=INK, width=1.3, dash="dotted")
    for k, (u, v) in enumerate(((8.0, 6.45), (9.6, 6.5), (11.2, 6.45), (12.6, 6.35), (8.0, 1.95), (9.6, 1.9), (11.2, 1.95), (12.6, 2.05))):
        hexagon(c, u, v, 0.2)
        for a in (30, 150, 270):
            drop(c, u + 0.42 * math.cos(math.radians(a)), v + 0.4 * math.sin(math.radians(a)) - 0.05, 0.09)
    for x, what, said, ink in ((0.5, "-", r"$\mathrm{COO^-}$", "#B91C1C"), (2.6, "h", r"$\mathrm{COOH}$", INK), (4.9, "m", r"$\mathrm{COOCH_3}$", INK)):
        c.circle((x, 0.6), 0.15, color=ink if what == "-" else GREY, fill="#E5E7EB" if what == "m" else "white", width=1.0)
        if what == "-":
            c.segment((x - 0.08, 0.6), (x + 0.08, 0.6), color=ink, width=1.2)
        words(c, x + 0.28, 0.6, said, "right", ink)
    drop(c, 7.6, 0.53, 0.12)
    words(c, 7.9, 0.6, "water", "right", WATER)
    hexagon(c, 9.45, 0.6, 0.18)
    words(c, 9.75, 0.6, "sugar", "right", SUGAR)
    c.segment((11.1, 0.6), (11.6, 0.6), color=INK, width=1.3, dash="dotted")
    words(c, 11.7, 0.6, "attraction", "right")


@figure("e3-02-pectin-with-calcium", size=(FULL, 2.3), kind="particles",
        alt="Two chains of green rings that run beside each other as zigzag lines. In each room between them sits a purple ball with the sign Ca two plus, and next to it a minus sign from each chain.")
def with_calcium(c):
    page(c, FULL, 2.3)
    y0, step, high = 3.35, 1.3, 0.55
    n = 9
    ion = "#7E22CE"
    for s in (1, -1):
        pts = [(1.25 + step * k * 0.98, y0 + s * (1.02 + (high if k % 2 else -high) * 0.75)) for k in range(n)]
        c.path(pts, color=CENTRE, width=1.8)
        for k, o in enumerate(pts):
            hexagon(c, *o, 0.29, CENTRE, tint(CENTRE, 0.75))
            if k % 2:
                q = (o[0], o[1] - s * 0.58)
                c.segment((o[0], o[1] - s * 0.29), q, color=INK, width=1.0)
                c.circle(q, 0.15, color="#B91C1C", fill="white", width=1.0)
                c.segment((q[0] - 0.08, q[1]), (q[0] + 0.08, q[1]), color="#B91C1C", width=1.2)
    for k in range(1, n, 2):
        x = 1.25 + step * k * 0.98
        c.circle((x, y0), 0.42, color=ion, fill=tint(ion, 0.8), width=1.2)
        c.text((x, y0), r"$\mathrm{Ca^{2+}}$", color=ion, size="footnotesize")
    c.circle((1.0, 0.55), 0.15, color="#B91C1C", fill="white", width=1.0)
    c.segment((0.92, 0.55), (1.08, 0.55), color="#B91C1C", width=1.2)
    words(c, 1.3, 0.55, r"$\mathrm{COO^-}$ of a chain", "right", "#B91C1C")
    hexagon(c, 5.6, 0.55, 0.22, CENTRE, tint(CENTRE, 0.75))
    words(c, 5.95, 0.55, "one ring of galacturonic acid", "right", CENTRE)
