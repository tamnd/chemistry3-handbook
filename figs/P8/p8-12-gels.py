"""P8, Chapter 12: gels, and liquids that stand until they are pushed (sections 12.6 and 12.7, the lab of gelatine)."""

from _p8_12 import (BACK, BLUE, COAT, FILL, FULL, MAIN, MARK, MUD, ORANGE, RED, WATER, Paper, arrow, dot, figure, math, page, polar, random, says, scatter, smooth, tint, tumbler, words)

SEA = tint(WATER, 0.75)


def net(c, x0, y0, x1, y1, spots, links, seed, knot=0.055, width=1.2):
    """Loose threads between the spots, with a knot at each spot."""
    rnd = random.Random(seed)
    for i, j in links:
        p, q = spots[i], spots[j]
        a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) + 90
        far = math.dist(p, q)
        mid = [polar((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t), a, rnd.uniform(-0.16, 0.16) * far) for t in (0.3, 0.7)]
        mid = [(min(max(u, x0 + 0.05), x1 - 0.05), min(max(v, y0 + 0.05), y1 - 0.05)) for u, v in mid]
        c.path(smooth([p, *mid, q], 8), color=COAT, width=width, layer=MAIN)
    for k in sorted({k for g in links for k in g}):
        c.circle(spots[k], knot, color=COAT, fill=COAT, width=0.5, layer=MARK)


def near(spots, n):
    """Each spot takes the hands of its n nearest neighbours."""
    out = set()
    for i, p in enumerate(spots):
        for j in sorted(range(len(spots)), key=lambda j, p=p: math.dist(p, spots[j]))[1:n + 1]:
            out.add((min(i, j), max(i, j)))
    return sorted(out)


@figure("p8-12-net-through-the-glass", size=(FULL, 2.7), kind="drawing",
        alt="Three glasses with green threads in water. Left, short single threads. Middle, a few pieces of net that do not touch one another. Right, one net that goes from wall to wall and from the floor to the top.")
def through(c):
    page(c, FULL, 2.7)
    w, y, h = 3.4, 1.25, 4.6
    for k, (t, u) in enumerate((("loose threads", "a liquid"), ("pieces of net", "a thick liquid"), ("one net", "a gel"))):
        x = 0.6 + 4.45 * k
        c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=SEA, layer=BACK)
        c.segment((x, y + h), (x + w, y + h), color=WATER, width=1.0)
        spots = scatter(random.Random(12), 62, (x + 0.12, y + 0.12, x + w - 0.12, y + h - 0.12), 0.42, 9000)
        if k == 0:
            rnd = random.Random(4)
            for p in scatter(rnd, 26, (x + 0.4, y + 0.35, x + w - 0.4, y + h - 0.35), 0.62, 9000):
                a = rnd.uniform(0, 180)
                pts = [polar(polar(p, a, d), a + 90, rnd.uniform(-0.13, 0.13)) for d in (-0.32, -0.12, 0.12, 0.32)]
                c.path(smooth(pts, 8), color=COAT, width=1.2)
        elif k == 1:
            middles = [(x + 0.75, y + 0.8), (x + 2.6, y + 1.35), (x + 0.85, y + 2.7), (x + 2.55, y + 3.75)]
            for m in middles:
                near_m = [p for p in spots if math.dist(p, m) < 0.76]
                net(c, x, y, x + w, y + h, near_m, near(near_m, 2), 3)
        else:
            side = [(x + s * w, y + v) for s in (0, 1) for v in (0.6, 1.5, 2.5, 3.5)] + [(x + v, y) for v in (0.9, 1.9, 2.8)]
            net(c, x, y, x + w, y + h, spots + side, near(spots + side, 3), 5)
        tumbler(c, x, y, w, h + 0.6)
        words(c, x + w / 2, 0.82, t)
        words(c, x + w / 2, 0.35, u, colour="mutedtext")


@figure("p8-12-little-is-enough", size=(FULL, 2.8), kind="graph",
        alt="A graph with both scales in steps of ten: stiffness in pascal against the share of gelatine in percent. Three points: 2.5 Pa at 1 percent, 210 at 3, and 830 at 5. A dashed line from the first point, twice as much and "
            "twice as stiff, stays far below the other two.")
def little(c):
    page(c, FULL, 2.8)
    p = Paper(c, (1.7, 12.6), (1.25, 6.1), (0.5, 10), (1, 1000), xlog=True, ylog=True)
    p.left([1, 10, 100, 1000], "stiffness, in Pa", grid=True)
    p.bottom([0.5, 1, 2, 5, 10], "gelatine, in percent", grid=True)
    pts = ((1, 2.5), (3, 210), (5, 830))
    c.path([p.at(*q) for q in pts], color=ORANGE, width=1.2)
    p.curve(lambda u: 2.5 * u, 0.5, 10, color="ink", width=1.2, dash="dashed")
    for q in pts:
        dot(c, p.at(*q), "dot", ORANGE, 0.11)
        words(c, p.at(*q)[0] - 0.2, p.at(*q)[1] + 0.2, f"{q[1]:g} Pa", pos="left", colour=ORANGE)
    words(c, *p.at(3.2, 4.4), "twice as much, twice as stiff", pos="right")
    says(c, 13.3, 6.6, "measured")


SIDE = 60


def lumps(n, seed, sink):
    """Grains on a square board. All walk by chance, and those that touch stick and walk on together. When `sink` is set, the lumps fall at the end."""
    rnd = random.Random(seed)
    spots = set()
    while len(spots) < n:
        spots.add((rnd.randrange(SIDE), rnd.randrange(SIDE)))
    sets = [{p} for p in sorted(spots)]
    steps = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def merge(sets):
        """Lumps that touch become one."""
        home = {p: k for k, s in enumerate(sets) for p in s}
        root = list(range(len(sets)))

        def top(k):
            while root[k] != k:
                k = root[k]
            return k
        for (u, v), k in home.items():
            for a, b in ((1, 0), (0, 1)):
                j = home.get((u + a, v + b))
                if j is not None:
                    root[top(j)] = top(k)
        out = {}
        for k, s in enumerate(sets):
            out.setdefault(top(k), set()).update(s)
        return [out[k] for k in sorted(out)]

    def reach(sets):
        return any({0, SIDE - 1} <= {p[0] for p in s} and {0, SIDE - 1} <= {p[1] for p in s} for s in sets)
    sets = merge(sets)
    for _ in range(6000):
        if len(sets) == 1 or reach(sets):
            break
        k = rnd.randrange(len(sets))
        if rnd.random() > len(sets[k]) ** -0.5:
            continue
        a, b = rnd.choice(steps)
        new = {(u + a, v + b) for u, v in sets[k]}
        others = set().union(*(s for j, s in enumerate(sets) if j != k))
        if all(0 <= u < SIDE and 0 <= v < SIDE for u, v in new) and not new & others:
            sets[k] = new
            if any((u + i, v + j) in others for u, v in new for i, j in steps):
                sets = merge(sets)
    if sink:
        moved = True
        while moved:
            moved = False
            for k in sorted(range(len(sets)), key=lambda k: min(v for _, v in sets[k])):
                others = set().union(*(s for j, s in enumerate(sets) if j != k))
                while True:
                    new = {(u, v - 1) for u, v in sets[k]}
                    if min(v for _, v in new) < 0 or new & others:
                        break
                    sets[k], moved = new, True
    return sets, reach(sets)


@figure("p8-12-grains-in-a-chain", size=(FULL, 3.0), kind="particles",
        alt="Two squares with brown grains in water. Left, few grains: several branched lumps lie on the floor and clear water is over them. Right, more grains: one net with holes goes from wall to wall and from the floor to the top.")
def chain(c):
    page(c, FULL, 3.0)
    s = 5.6 / SIDE
    for x, n, seed, t, u in ((0.6, 330, 4, "few grains", "the lumps sink"), (7.25, 1100, 6, "more grains", "one net, and it stands")):
        y = 1.25
        sets, whole = lumps(n, seed, x < 5)
        assert whole == (x > 5)
        c.path([(x, y), (x + 5.6, y), (x + 5.6, y + 5.6), (x, y + 5.6)], closed=True, color=None, fill=SEA, layer=BACK)
        big = max(sets, key=len)
        for g in sets:
            for a, b in g:
                c.circle((x + (a + 0.5) * s, y + (b + 0.5) * s), 0.5 * s, color=MUD, width=0.3, fill=tint(MUD, 0.15 if g is big and whole else 0.4), layer=MAIN)
        tumbler(c, x, y, 5.6, 5.7)
        words(c, x + 2.8, 0.82, t)
        words(c, x + 2.8, 0.36, u, colour="mutedtext")
    says(c, 13.35, 7.35, "simulated")


def stress(g):
    return 17.4 + 9.6 * g ** 0.395


assert round(stress(1)) == 27 and round(stress(100) / 100, 1) == 0.8


@figure("p8-12-solid-until-pushed", size=(FULL, 2.8), kind="graph",
        alt="Two graphs. Left, the stress of ketchup against the shear rate from 0 to 100 per second: the line starts at 17.4 Pa and rises to 77 Pa in a bend. Right, the viscosity with both scales in steps of ten: it falls from 1800 Pa s at 0.01 per "
            "second to 0.8 at 100.")
def until(c):
    page(c, FULL, 2.8)
    p = Paper(c, (1.2, 6.1), (1.25, 5.9), (0, 100), (0, 80))
    p.left([0, 20, 40, 60, 80], "stress, in Pa", grid=True)
    p.bottom([0, 50, 100], "shear rate, in 1/s")
    c.path([p.at((k / 60) ** 2 * 100, stress((k / 60) ** 2 * 100)) for k in range(61)], color=ORANGE, width=2.0)
    dot(c, p.at(0, 17.4), "ring", RED, 0.12)
    words(c, *p.at(10, 11), "the start, 17.4 Pa", pos="right", colour=RED)
    q = Paper(c, (8.1, 13.0), (1.25, 5.9), (0.01, 100), (0.1, 10000), xlog=True, ylog=True)
    q.left([0.1, 1, 10, 100, 1000, 10000], "viscosity, in Pa s", grid=True)
    q.bottom([0.01, 0.1, 1, 10, 100], "shear rate, in 1/s")
    q.curve(lambda g: stress(g) / g, 0.01, 100, color=ORANGE, width=2.0)
    for g, t, side in ((1, "27", 1), (100, "0.8", -1)):
        dot(c, q.at(g, stress(g) / g), "dot", ORANGE, 0.1)
        words(c, q.at(g, 1)[0] + 0.15 * side, q.at(g, stress(g) / g)[1] + (0.3 if side > 0 else -0.35), t, pos="right" if side > 0 else "left")
    says(c, 13.35, 6.75, "computed")


def hands(heal, k=0.12, dt=0.02, end=120.0):
    """The share of the hands that hold: f' = (1 - f)/heal - k g f, with the shear rate g(t). Small steps."""
    f, out = 1.0, []
    for i in range(int(end / dt) + 1):
        t = i * dt
        out.append((t, f))
        f += dt * ((1 - f) / heal - k * rate(t) * f)
    return out


def rate(t):
    return 10.0 if 20 <= t < 40 else 0.0


@figure("p8-12-waits-and-sets", size=(FULL, 3.0), kind="graph",
        alt="Two graphs over one time from 0 to 120 seconds. Above, the shear rate is 10 per second between 20 and 40 s and zero else. Below, the share of hands that hold falls at once from 100 percent; the blue line is back at 100 percent within "
            "10 s of rest, and the red line is still under 40 percent at the end.")
def waits(c):
    page(c, FULL, 3.0)
    a, b = hands(2.0), hands(200.0)
    # a second way: at rest the open hands close as exp(-t/heal)
    for run, heal in ((a, 2.0), (b, 200.0)):
        f0, f1 = run[2000][1], run[-1][1]
        assert abs((1 - f1) - (1 - f0) * math.exp(-80 / heal)) < 2e-3
    p = Paper(c, (1.6, 12.8), (5.3, 6.8), (0, 120), (0, 12))
    p.left([0, 10], "shear rate, in 1/s")
    c.path([p.at(0, 0), p.at(20, 0), p.at(20, 10), p.at(40, 10), p.at(40, 0), p.at(120, 0)], color="ink", width=1.8)
    c.segment(p.at(0, 0), p.at(120, 0), color="ink", width=0.8)
    q = Paper(c, (1.6, 12.8), (1.2, 4.4), (0, 120), (0, 100))
    q.left([0, 50, 100], "hands that hold, in percent", grid=True)
    q.bottom([0, 20, 40, 60, 80, 100, 120], "time, in s")
    for run, k in ((a, BLUE), (b, RED)):
        c.path([q.at(t, 100 * f) for t, f in run[::20]], color=k, width=2.0)
    words(c, *q.at(50, 84), "heals in 2 s", pos="right", colour=BLUE)
    words(c, *q.at(72, 38), "heals in 200 s", pos="right", colour=RED)
    says(c, 13.35, 7.35, "invented")


# ------------------------------------------------------------------------------------------------------ the lab
def tumbled(c, x, y, low, high, h, level, fill, label=(), size="small"):
    """A cup from the side with a liquid or a jelly in it, and a label."""
    def half(z):
        return low + (high - low) * z / h
    c.path([(x - low, y), (x + low, y), (x + half(level), y + level), (x - half(level), y + level)], closed=True, color=None, fill=fill, layer=BACK)
    c.segment((x - half(level), y + level), (x + half(level), y + level), color="#A9853B", width=0.9)
    c.path([(x - high, y + h), (x - low, y), (x + low, y), (x + high, y + h)], color="#57606B", width=1.4, layer=MARK)
    if label:
        words(c, x, y + 0.5 * level, list(label), size=size, line=0.36)


@figure("p8-12-lab-gelatine", size=(FULL, 3.5), kind="apparatus",
        alt="Two pictures. The first day: a cup with a strong liquid stands above four cups, and arrows go down to them. They carry the numbers 0.5, 1, 2 and 3 percent. The next day: a cup of jelly with a ruler over its rim, and a coin lies on the "
            "jelly. A label says LAB, DO NOT EAT, DO NOT DRINK.")
def gelatine(c):
    page(c, FULL, 3.5)
    jelly = "#EBD9A4"
    words(c, 0.3, 8.4, "the first day", pos="right")
    words(c, 9.1, 8.4, "the next day", pos="right")
    c.segment((8.65, 0.4), (8.65, 8.6), color="muted", width=0.8, dash="dashed")
    tumbled(c, 4.2, 5.6, 0.75, 0.98, 2.2, 1.6, "#DDBB62")
    words(c, 5.35, 6.7, ["the strong", "liquid"], pos="right", size="small", line=0.36)
    for k, t in enumerate(("0.5 \\%", "1 \\%", "2 \\%", "3 \\%")):
        x = 1.2 + 2.0 * k
        tumbled(c, x, 1.75, 0.68, 0.88, 2.1, 1.45, tint(jelly, 0.75 - 0.25 * k))
        words(c, x, 2.45, t)
        arrow(c, (4.2 + (x - 4.2) * 0.35, 5.35), (x, 4.1), "#A9853B", 1.3)
    words(c, 4.2, 1.2, "the rest is water", size="small", colour="mutedtext")
    c.path([(0.55, 0.05), (7.85, 0.05), (7.85, 0.85), (0.55, 0.85)], closed=True, color="ink", width=0.9, fill="white", layer=MARK)
    words(c, 4.2, 0.45, "each cup: LAB, DO NOT EAT, DO NOT DRINK", size="small")
    # the next day
    x, y, low, high, h, level = 11.1, 1.75, 1.35, 1.75, 4.3, 3.0
    tumbled(c, x, y, low, high, h, level, jelly)
    dip = [(x + u, y + level - 0.16 * math.exp(-(u / 0.75) ** 2)) for u in [(-1.62 + 3.24 * i / 40) for i in range(41)]]
    c.path([*dip, (x + 1.6, y + level + 0.02), (x - 1.6, y + level + 0.02)], closed=True, color=None, fill="white", layer=MAIN)
    c.path(dip, color="#A9853B", width=1.0, layer=MARK)
    c.path([(x - 0.5, y + level - 0.14), (x + 0.5, y + level - 0.14), (x + 0.5, y + level - 0.03), (x - 0.5, y + level - 0.03)], closed=True, color="ink", width=0.9, fill="#D9B44A", layer=MARK)
    c.path([(x - 2.0, y + h), (x + 2.1, y + h), (x + 2.1, y + h + 0.42), (x - 2.0, y + h + 0.42)], closed=True, color="ink", width=1.0, fill="#F3E3BE", layer=MARK)
    for i in range(1, 40):
        c.segment((x - 2.0 + 0.1 * i, y + h), (x - 2.0 + 0.1 * i, y + h + (0.2 if i % 5 == 0 else 0.11)), color="ink", width=0.5, layer=MARK)
    c.arrow((x - 1.05, y + h), (x - 1.05, y + level - 0.02), both=True, width=1.1, layer=MARK)
    words(c, x - 0.85, y + 3.75, "how deep", pos="right", size="small")
    words(c, x + 0.62, y + level + 0.2, "a coin", pos="right", size="small")
    words(c, x, 7.0, "a ruler over the rim", size="small")
    c.path([(x - 1.3, y + 0.45), (x + 1.3, y + 0.45), (x + 1.3, y + 2.15), (x - 1.3, y + 2.15)], closed=True, color="ink", width=0.9, fill="white", layer=MARK)
    words(c, x, y + 1.3, ["LAB,", "DO NOT EAT,", "DO NOT DRINK"], size="small", line=0.47)


@figure("p8-12-problem-threads-or-walls", size=(FULL, 2.7), kind="drawing",
        alt="Two boxes built from brown balls. In the left one the balls stand only along the twelve edges. In the right one they also fill the faces, which become closed walls.")
def boxes(c):
    page(c, FULL, 2.7)
    n, step, r = 8, 0.44, 0.23

    def at(o, a, b, d):
        return o[0] + step * (a + 0.42 * b), o[1] + step * (d + 0.3 * b)
    for o, full, t in (((1.3, 1.2), False, "threads along the edges"), ((8.0, 1.2), True, "walls")):
        balls = []
        for a in range(n):
            for b in range(n):
                for d in range(n):
                    ends = sum(v in (0, n - 1) for v in (a, b, d))
                    if ends >= 2 or (full and ends == 1):
                        balls.append((a, b, d))
        for a, b, d in sorted(balls, key=lambda q: (-q[1], q[2], q[0])):
            c.circle(at(o, a, b, d), r, color="#5B3F1E", width=0.6, fill=tint(MUD, 0.3 + 0.045 * b), layer=FILL)
        words(c, o[0] + step * 5.0, 0.45, t)
