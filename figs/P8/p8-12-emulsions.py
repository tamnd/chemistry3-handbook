"""P8, Chapter 13: emulsions and grains at the skin of a drop (section 13.1 and its problems)."""

from _p8_12 import (BACK, BLUE, EDGE, FILL, FULL, GREY, MAIN, MARK, MUD, OIL, OILEDGE, ORANGE, RED, SOOT, WATER, Paper, arrow, figure, grain, math, page, polar, random, says, scatter, soap,
                    tint, tumbler, words)

SEA = tint(WATER, 0.7)
FAT = tint(OIL, 0.45)


def drop(c, x, y, r, oil=True, width=1.1, layer=FILL):
    c.circle((x, y), r, color=OILEDGE if oil else EDGE, width=width, fill=FAT if oil else tint(WATER, 0.55), layer=layer)


def skin(c, x, y, r, n, length=0.32, oil=True, size=0.065, only=None, start=0.0):
    """Soaps on a drop: the heads look at the water, so they sit outside a drop of oil and inside a drop of water."""
    for k in range(n):
        a = start + 360 * k / n
        if only and not only(a):
            continue
        s = 1 if oil else -1
        soap(c, polar((x, y), a, r + s * 0.5 * size), a + (180 if oil else 0), -1, length, size, corners=3, swing=0.02, width=0.8)


@figure("p8-12-oil-in-water-water-in-oil", size=(FULL, 2.9), kind="drawing",
        alt="Two panels. Left, yellow drops of oil in blue water, and a guard with one large head and one tail. Right, blue drops of water in yellow oil, and a guard with a small head and two large tails. In both the tails are in the "
            "oil and the heads in the water.")
def two_kinds(c):
    page(c, FULL, 2.9)
    for x, oil in ((0.35, True), (6.95, False)):
        c.path([(x, 1.2), (x + 6.15, 1.2), (x + 6.15, 6.3), (x, 6.3)], closed=True, color="muted", width=0.8, fill=SEA if oil else FAT, layer=BACK)
        for u, v, r in ((1.45, 1.5, 1.05), (1.35, 3.85, 0.9), (3.65, 2.95, 1.0)):
            drop(c, x + u, 1.2 + v, r, oil)
            if oil:
                skin(c, x + u, 1.2 + v, r, 18, 0.34, True, 0.1)
            else:
                for k in range(18):
                    a = 20 * k
                    p = polar((x + u, 1.2 + v), a, r - 0.05)
                    for e in (-14, 14):
                        soap(c, p, a + e, -1, 0.36, 0.06, corners=3, swing=0.02, width=0.9)
        words(c, x + 3.07, 0.75, "oil in water" if oil else "water in oil")
        # one guard, larger
        p = (x + 5.35, 1.2 + (4.35 if oil else 3.55))
        if oil:
            soap(c, p, -90, -1, 1.1, 0.3, corners=6, swing=0.05, width=1.6)
        else:
            for e in (-20, 20):
                soap(c, p, 90 + e, -1, 1.0, 0.14, corners=6, swing=0.05, width=1.6)
        words(c, p[0], 2.0, ["the", "guard"], size="small", line=0.36)
    words(c, 0.35 + 3.65, 4.15, "oil", colour="#6B4E0A")
    words(c, 6.95 + 3.65, 4.15, "water", colour=EDGE)
    words(c, 0.35 + 2.55, 5.9, "water", colour=EDGE)
    words(c, 6.95 + 3.75, 5.6, "oil", colour="#6B4E0A")
    words(c, 6.73, 0.25, "same amounts of oil and water", colour="mutedtext", size="small")


@figure("p8-12-outside-is-where-it-dissolves", size=(FULL, 3.1), kind="drawing",
        alt="Two rows, each with two drops that nearly touch. Above, drops of oil in water: the space between them is full of soaps, some on the drops and some free. Below, drops of water in oil: free soaps swim inside the drops, and "
            "there is nothing in the oil between them.")
def outside(c):
    page(c, FULL, 3.1)
    for y, oil in ((4.1, True), (0.25, False)):
        c.path([(0.35, y), (9.3, y), (9.3, y + 3.45), (0.35, y + 3.45)], closed=True, color="muted", width=0.8, fill=SEA if oil else FAT, layer=BACK)
        m = y + 1.72
        r, gap = 1.25, 0.62
        for s in (-1, 1):
            x = 4.82 + s * (r + gap / 2)
            drop(c, x, m, r, oil)
            skin(c, x, m, r, 26 if oil else 14, 0.36, oil, 0.075, start=0 if oil else 13)
        rnd = random.Random(3)
        if oil:
            spots = [(4.82, m + h, a) for h, a in ((-0.95, 60), (-0.5, 95), (0.0, 80), (0.45, 100), (0.95, 120))] + [(0.75, m + 1.1, 30), (0.8, m - 0.9, 80), (8.7, m + 0.8, 200), (8.75, m - 1.1, 120), (2.9, m + 1.45, 10), (6.7, m - 1.5, 170)]
            for u, v, a in spots:
                soap(c, polar((u, v), a, -0.15), a, -1, 0.32, 0.075, corners=3, swing=0.02, width=0.8)
        else:
            for s in (-1, 1):
                x = 4.82 + s * (r + gap / 2)
                for u, v in scatter(rnd, 7, (-0.8, -0.8, 0.8, 0.8), 0.5):
                    a = rnd.uniform(0, 360)
                    soap(c, polar((x + 0.95 * u, m + 0.95 * v), a, -0.15), a, -1, 0.32, 0.075, corners=3, swing=0.02, width=0.8)
        words(c, 9.65, m + 0.75, "drops of oil" if oil else "drops of water", pos="right")
        words(c, 9.65, m - 0.15, ["The guard is there", "to fill a gap."] if oil else ["The guard is inside,", "the film is empty."], pos="right", size="small", colour="mutedtext")


RANGES = ((3, 6, "water in oil", OILEDGE), (7, 9, "wetting", GREY), (8, 16, "oil in water", BLUE), (13, 16, "washing", ORANGE), (16, 18, "makes oils dissolve", "#0F766E"))


@figure("p8-12-hlb-line", size=(FULL, 2.2), kind="drawing",
        alt="A line from 0 to 20. Bars show the uses: 3 to 6 water in oil, 7 to 9 wetting, 8 to 16 oil in water, 13 to 16 washing, 16 to 18 makes oils dissolve. The left end likes oil, the right end likes water.")
def hlb(c):
    page(c, FULL, 2.2)

    def at(v):
        return 1.0 + 0.57 * v
    y = 1.35
    c.segment((at(0), y), (at(20), y), width=1.2)
    for v in range(0, 21):
        c.segment((at(v), y), (at(v), y - (0.18 if v % 5 == 0 else 0.1)), width=0.9)
        if v % 5 == 0:
            words(c, at(v), y - 0.45, str(v))
    words(c, at(0), 0.3, "likes oil", pos="right", colour=OILEDGE)
    words(c, at(20), 0.3, "likes water", pos="left", colour=BLUE)
    words(c, at(10), 0.3, "HLB")
    for (a, b, t, k), row in zip(RANGES, (0, 1, 0, 1, 2), strict=True):
        h = y + 0.35 + 1.15 * row
        c.path([(at(a), h), (at(b), h), (at(b), h + 0.42), (at(a), h + 0.42)], closed=True, color=k, width=1.0, fill=tint(k, 0.7), layer=FILL)
        words(c, at((a + b) / 2), h + 0.72, t, colour=k, size="small")


def deep(angle, r=10e-9, tension=0.050, kt=4.1164e-21):
    """The easier way out of the skin for a ball, in kT."""
    return math.pi * r * r * tension * (1 - abs(math.cos(math.radians(angle)))) ** 2 / kt


assert abs(deep(90) / 3816 - 1) < 0.002 and abs(deep(60) / deep(90) - 0.25) < 1e-9 and round(100 * deep(30) / deep(90), 1) == 1.8


@figure("p8-12-grain-sits-deep", size=(FULL, 3.0), kind="graph",
        alt="A graph of the energy to take a ball out of the skin, in thousand kT, against its angle from 0 to 180 degrees. The curve is nearly zero at the ends and has a pointed top of 3.8 at 90 degrees. Three small pictures show a ball "
            "mostly in the water at 30 degrees, half and half at 90, and mostly in the oil at 150.")
def sits(c):
    page(c, FULL, 3.0)
    p = Paper(c, (1.5, 12.9), (1.2, 4.45), (0, 180), (0, 4))
    p.left([0, 1, 2, 3, 4], "energy to take it out, in 1000 $k_\\mathrm{B}T$", grid=True)
    p.bottom([0, 30, 60, 90, 120, 150, 180], "angle, in degrees, measured in the water")
    p.curve(lambda a: deep(a) / 1000, 0, 90, color=ORANGE, width=2.0)
    p.curve(lambda a: deep(a) / 1000, 90, 180, color=ORANGE, width=2.0)
    for a in (30, 90, 150):
        x = p.at(a, 0)[0]
        r, y = 0.43, 6.2
        h = r * math.cos(math.radians(a))         # the skin lies this far over the middle of the ball
        lo, hi = 5.3, 7.1
        c.path([(x - 1.35, lo), (x + 1.35, lo), (x + 1.35, y), (x - 1.35, y)], closed=True, color=None, fill=SEA, layer=BACK)
        c.path([(x - 1.35, y), (x + 1.35, y), (x + 1.35, hi), (x - 1.35, hi)], closed=True, color=None, fill=FAT, layer=BACK)
        c.segment((x - 1.35, y), (x + 1.35, y), color=EDGE, width=1.2, layer=MAIN)
        grain(c, x, y - h, r, SOOT, 0.45, layer=MARK)
        if a == 30:
            words(c, x - 1.27, 6.8, "oil", pos="right", size="small")
            words(c, x - 1.27, 5.58, "water", pos="right", size="small")
        words(c, x + 1.27, lo + 0.25, f"{a}°", pos="left", size="small")
    says(c, 13.3, 4.1, "computed")


def coated(c, x, y, r, s, seed=0, oil=True, colour=MUD, only=None):
    """A drop with a full coat of grains of the radius s."""
    drop(c, x, y, r, oil)
    n = int(math.pi / math.asin(s / r))
    for k in range(n):
        a = seed + 360 * k / n
        if only is None or only(a):
            grain(c, *polar((x, y), a, r), s, colour, 0.35, layer=MARK)


@figure("p8-12-grains-as-guards", size=(FULL, 2.6), kind="drawing",
        alt="Left, a large drop of oil in water with a closed ring of brown grains on its skin. Right, two smaller coated drops touch, grain on grain, and a layer of water stays between the oil of both.")
def guards(c):
    page(c, FULL, 2.6)
    c.path([(0.3, 0.9), (13.15, 0.9), (13.15, 6.4), (0.3, 6.4)], closed=True, color=None, fill=SEA, layer=BACK)
    coated(c, 3.0, 3.65, 1.95, 0.24)
    words(c, 3.0, 3.65, "oil")
    words(c, 0.6, 6.05, "water", pos="right", colour=EDGE)
    r, s = 1.35, 0.24
    x0, x1 = 7.55, 7.55 + 2 * r + 2 * s
    for x, a in ((x0, 0), (x1, 180)):
        coated(c, x, 3.65, r, s, a)
        words(c, x, 3.65, "oil")
    m = (x0 + x1) / 2
    words(c, m, 5.75, "grain on grain")
    c.segment((m, 5.5), (m, 4.0), color="ink", width=0.8, layer=MARK)
    words(c, 3.0, 0.45, "a coat of grains")
    words(c, m, 0.45, "two drops meet")


@figure("p8-12-four-ends-of-an-emulsion", size=(FULL, 2.9), kind="drawing",
        alt="Four glasses with drops of oil in water. Rise: the drops lie together at the top. Stick: the drops hang together in loose groups. Join: a few large drops and a layer of oil. Feed: large drops grow, and small ones shrink. "
            "Under the first two: a stir brings it back. Under the last two: only new work.")
def ends(c):
    page(c, FULL, 2.9)
    w, h, y, level = 2.55, 4.6, 1.6, 4.2
    for k, t in enumerate(("rise", "stick", "join", "feed")):
        x = 0.4 + 3.37 * k
        c.path([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], closed=True, color=None, fill=SEA, layer=BACK)
        c.segment((x, y + level), (x + w, y + level), color=WATER, width=1.0)
        r = 0.21
        if k == 0:
            for row in range(4):
                for j in range(6 - row % 2):
                    drop(c, x + 0.24 + 0.42 * j + 0.21 * (row % 2), y + level - 0.24 - 0.37 * row, r - 0.015)
            arrow(c, (x + w / 2, y + 0.6), (x + w / 2, y + 1.9), "muted", 1.6)
        elif k == 1:
            for u, v, n, s in ((0.65, 0.75, 6, 1), (1.85, 1.75, 7, 2), (0.75, 2.95, 7, 5), (1.95, 3.55, 4, 7)):
                rnd = random.Random(s)
                got = [(x + u, y + v)]
                while len(got) < n:
                    q = polar(rnd.choice(got), rnd.uniform(0, 360), 2 * r + 0.01)
                    if x + r + 0.05 < q[0] < x + w - r - 0.05 and y + r + 0.05 < q[1] < y + level - r - 0.05 and all(math.dist(q, g) > 2 * r for g in got):
                        got.append(q)
                for q in got:
                    drop(c, *q, r)
        elif k == 2:
            c.path([(x, y + level - 0.75), (x + w, y + level - 0.75), (x + w, y + level), (x, y + level)], closed=True, color=OILEDGE, width=1.0, fill=FAT, layer=FILL)
            for u, v, q in ((0.85, 0.85, 0.42), (1.8, 2.35, 0.55), (0.6, 2.6, 0.3), (2.05, 0.9, 0.25)):
                drop(c, x + u, y + v, q)
            for s in (-1, 1):                     # two that join
                drop(c, x + 0.95 + s * 0.24, y + 1.75, 0.3)
            c.path([polar((x + 0.95 + s * 0.24, y + 1.75), a, 0.285) for s, a in ((-1, 35), (1, 145), (1, 215), (-1, -35))], closed=True, color=None, fill=FAT, layer=MAIN)
        else:
            big = ((0.8, 3.1, 0.6), (1.75, 1.35, 0.62))
            for q in big:
                drop(c, x + q[0], y + q[1], q[2])
            for u, v, q in ((1.95, 3.4, 0.16), (2.1, 2.65, 0.11), (0.55, 1.75, 0.15), (0.55, 0.75, 0.1), (1.35, 2.35, 0.09), (2.2, 0.35, 0.13)):
                drop(c, x + u, y + v, q)
                b = min(big, key=lambda g, u=u, v=v: math.dist((u, v), g[:2]) - g[2])
                a = math.degrees(math.atan2(b[1] - v, b[0] - u))
                far = math.dist((u, v), b[:2]) - b[2] - q
                if far > 0.35:
                    arrow(c, polar((x + u, y + v), a, q + 0.05), polar((x + u, y + v), a, q + far - 0.04), RED, 1.0, layer=MARK)
        tumbler(c, x, y, w, h)
        words(c, x + w / 2, 1.15, t)
    for a, b, t in ((0.4, 6.32, "a stir brings it back"), (7.14, 13.06, "only new work brings it back")):
        c.path([(a, 0.75), (a, 0.62), (b, 0.62), (b, 0.75)], color="muted", width=0.9)
        words(c, (a + b) / 2, 0.28, t, colour="mutedtext")


@figure("p8-12-problem-more-oil", size=(FULL, 2.7), kind="drawing",
        alt="Four measuring glasses. Each holds 20 mL of water, and over it 10, 40, 60 and 180 mL of oil, drawn as if they had not been mixed.")
def more_oil(c):
    page(c, FULL, 2.7)
    per = 5.0 / 200
    for k, oil in enumerate((10, 40, 60, 180)):
        x, w, y = 1.0 + 3.2 * k, 1.75, 1.0
        a, b = y + 20 * per, y + (20 + oil) * per
        c.path([(x, y), (x + w, y), (x + w, a), (x, a)], closed=True, color=EDGE, width=0.8, fill=tint(WATER, 0.5), layer=BACK)
        c.path([(x, a), (x + w, a), (x + w, b), (x, b)], closed=True, color=OILEDGE, width=0.8, fill=FAT, layer=BACK)
        for v in range(0, 201, 20):
            c.segment((x, y + v * per), (x + (0.35 if v % 100 == 0 else 0.2), y + v * per), color="ink", width=0.7, layer=MARK)
        tumbler(c, x, y, w, 5.45)
        words(c, x + w / 2 + 0.04, max(b + 0.28, 0), f"oil {oil} mL", size="small")
        words(c, x + w / 2 + 0.12, y + 10 * per, "water", size="small")
    words(c, 6.73, 0.45, "before the mixing: 20 mL of water in each glass")


@figure("p8-12-problem-disc-or-ball", size=(FULL, 2.1), kind="drawing",
        alt="The skin between oil above and water below, seen from the side. A ball with the radius 10 nm sits half in each. Next to it a flat disc with the radius 36.5 nm and the thickness 1 nm lies in the skin.")
def disc_ball(c):
    page(c, FULL, 2.1)
    r, a, t = 10, 36.5, 1
    assert abs(math.pi * a * a * t / (4 / 3 * math.pi * r ** 3) - 1) < 0.002
    s = 0.088
    y = 2.6
    c.path([(0.3, 0.35), (13.15, 0.35), (13.15, y), (0.3, y)], closed=True, color=None, fill=SEA, layer=BACK)
    c.path([(0.3, y), (13.15, y), (13.15, 5.1), (0.3, 5.1)], closed=True, color=None, fill=FAT, layer=BACK)
    c.segment((0.3, y), (13.15, y), color=EDGE, width=1.0, layer=MAIN)
    x = 2.7
    grain(c, x, y, r * s, SOOT, 0.45, layer=MARK)
    c.arrow((x, y), (x + r * s, y), width=0.9, layer=MARK)
    words(c, x + 1.0, y + 0.95, "10 nm")
    u = 8.9
    c.path([(u - a * s, y - t * s / 2), (u + a * s, y - t * s / 2), (u + a * s, y + t * s / 2), (u - a * s, y + t * s / 2)], closed=True, color=SOOT, width=0.8, fill=SOOT, layer=MARK)
    c.arrow((u, y + 0.35), (u + a * s, y + 0.35), width=0.9, layer=MARK)
    words(c, u + a * s / 2, y + 0.7, "36.5 nm")
    words(c, u - a * s, y - 0.4, "1 nm thick", pos="right")
    words(c, 0.6, 4.7, "oil", pos="right")
    words(c, 0.6, 0.75, "water", pos="right")
    words(c, 12.9, 0.75, "to scale", pos="left", colour="mutedtext", size="small")
