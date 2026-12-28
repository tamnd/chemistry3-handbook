"""E3, Chapter 10: air in a net of protein, in a net of fat, in bread and in ice cream, and eight soft foods side by side."""

from _e3_10 import (
    AIR,
    DOUGH,
    FAT,
    FAT_LIGHT,
    FINE,
    FULL,
    GREY,
    ICE,
    INK,
    PALE,
    PLATE,
    PROTEIN,
    SEA,
    SYRUP,
    WALL,
    WATER,
    card,
    cells,
    crowd,
    fat_drop,
    figure,
    folded_plain,
    math,
    np,
    oil,
    page,
    random,
    rim,
    sea,
    soft,
    spline,
    spread,
    touching,
    way,
    words,
)


@figure("e3-10-foam-of-protein", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="A white bubble of air in pale blue water. Around it lies a wall of open red chains, crossing each other, with short parts that stick into the air. On the left folded red balls of protein float in the water, and arrows go from them to the border. Black rings mark places where chains hold each other.")
def foam_protein(c):
    page(c, FULL, 2.9)
    sea(c, (0.1, 0.1, 13.36, 7.2), PALE)
    x, y, r = 8.2, 3.65, 2.45
    c.circle((x, y), r, color=AIR, fill="white", width=0.8, layer=PLATE)
    n = 9
    for k in range(n):
        a0 = 2 * math.pi * k / n
        long = 2 * math.pi / n * 1.32
        pts = []
        for j in range(13):
            t = j / 12
            a = a0 + long * t
            pts.append((x + (r + 0.1 + 0.2 * math.sin(4.6 * math.pi * t + k)) * math.cos(a), y + (r + 0.1 + 0.2 * math.sin(4.6 * math.pi * t + k)) * math.sin(a)))
        c.path(spline(pts, 6), color=PROTEIN if k % 2 else "#DB6A84", width=2.4)
        for t in (0.18, 0.42, 0.7):
            a = a0 + long * t
            c.segment((x + (r + 0.05) * math.cos(a), y + (r + 0.05) * math.sin(a)), (x + (r - 0.42) * math.cos(a), y + (r - 0.42) * math.sin(a)), color=FAT, width=2.0)
        a = a0 + long * 0.88
        c.circle((x + (r + 0.12) * math.cos(a), y + (r + 0.12) * math.sin(a)), 0.27, color=INK, width=1.0)
    for u, v in ((1.0, 5.2), (1.1, 3.1), (2.6, 4.35), (2.7, 2.2)):
        folded_plain(c, u, v, 0.42)
    way(c, (3.2, 4.3), (5.15, 3.95))
    way(c, (3.25, 2.3), (5.35, 2.75))
    words(c, 1.9, 6.75, "water, and in it")
    words(c, 1.9, 6.31, "balls of protein")
    words(c, x, 3.65, "air")
    words(c, 12.0, 6.75, "opened chains")
    words(c, 12.0, 6.31, "hold each other")
    a = 2 * math.pi / n + 2 * math.pi / n * 1.32 * 0.88 - 2 * math.pi / n
    c.segment((11.7, 6.05), (x + (r + 0.4) * math.cos(a), y + (r + 0.4) * math.sin(a)), color=GREY, width=0.7)
    words(c, 12.0, 1.0, "oily parts")
    words(c, 12.0, 0.56, "lie in the air")
    b = 2 * math.pi * 8 / n + 2 * math.pi / n * 1.32 * 0.18
    c.segment((11.5, 1.25), (x + (r - 0.35) * math.cos(b), y + (r - 0.35) * math.sin(b)), color=GREY, width=0.7)


@figure("e3-10-foam-of-fat", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Left, two white bubbles in pale blue liquid. Yellow drops of fat sit on their borders and form a chain from one bubble to the other. Right, two drops enlarged: each has straight brown crystals in it, one crystal of the left drop goes through both skins into the right drop, and a yellow neck joins them.")
def foam_fat(c):
    page(c, FULL, 2.9)
    box = (0.1, 0.1, 8.0, 7.2)
    sea(c, box, PALE)
    r = 0.26
    axis = math.atan2(2.35 - 4.75, 5.65 - 2.35)                    # the line from one bubble to the other
    for x, y, R, first in ((2.35, 4.75, 1.55, axis), (5.65, 2.35, 1.5, axis + math.pi)):
        c.circle((x, y), R, color=AIR, fill="white", width=1.0, layer=PLATE)
        n = round(2 * math.pi * R / (2 * r))
        for k in range(n):
            if k % 7 == 5:
                continue
            a = 2 * math.pi * k / n + first
            fat_drop(c, x + (R + 0.06) * math.cos(a), y + (R + 0.06) * math.sin(a), r, a + math.pi / 2 + 0.3 * (k % 3 - 1), 3, 0.5, 1.0)
        words(c, x, y, "air")
    mid = (1.61 + math.hypot(3.3, 2.4) - 1.56) / 2
    fat_drop(c, 2.35 + mid * math.cos(axis), 4.75 + mid * math.sin(axis), r, axis, 3, 0.5, 1.0)
    for x, y in ((5.4, 6.2), (6.6, 5.6), (1.5, 1.4), (2.9, 1.1)):
        fat_drop(c, x, y, r, x, 3, 0.5, 1.0)
    fat_drop(c, 5.92, 6.24, r, 0.4, 3, 0.5, 1.0)
    fat_drop(c, 2.0, 1.52, r, 2.4, 3, 0.5, 1.0)
    words(c, 6.0, 6.85, "chains of drops")
    c.segment((5.6, 6.6), (4.12, 3.75), color=GREY, width=0.7)
    far = (8.35, 0.1, 13.36, 7.2)
    sea(c, far, PALE)
    r, y = 1.12, 3.75
    for x, s in ((9.72, 1), (12.0, -1)):
        c.circle((x, y), r, color=PROTEIN, fill=FAT_LIGHT, width=2.0)
    c.polygon([(10.76, y + 0.34), (10.96, y + 0.34), (10.96, y - 0.34), (10.76, y - 0.34)], color=None, fill=FAT_LIGHT)
    c.path([(10.77, y + 0.38), (10.86, y + 0.3), (10.95, y + 0.38)], color=PROTEIN, width=2.0)
    c.path([(10.77, y - 0.38), (10.86, y - 0.3), (10.95, y - 0.38)], color=PROTEIN, width=2.0)
    for p, q in (((9.2, 3.65), (11.75, 3.85)), ((9.05, 4.3), (10.1, 4.5)), ((9.2, 3.0), (10.0, 3.3)), ((9.5, 2.95), (10.25, 2.95)), ((11.9, 4.45), (12.75, 4.2)), ((12.05, 3.5), (12.8, 3.55)), ((11.6, 3.05), (12.4, 2.95)), ((9.35, 3.95), (9.8, 4.15))):
        c.segment(p, q, color="#713F12", width=3.0)
    words(c, 10.86, 6.75, "a crystal of fat")
    words(c, 10.86, 6.31, "goes through both skins")
    c.segment((10.86, 6.05), (10.86, 3.85), color=GREY, width=0.7)
    words(c, 10.86, 1.6, "liquid fat joins them,")
    words(c, 10.86, 1.16, "solid fat keeps their shape")
    rim(c, box)


@figure("e3-10-whipped-too-long", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three boxes with arrows between them. Cream: single yellow drops in blue water. Whipped cream: white bubbles with yellow drops on their borders and chains of drops between them. Butter: a yellow mass with small blue drops in it, and blue water below it.")
def too_long(c):
    page(c, FULL, 2.6)
    wide, low = 3.6, 1.35
    xs = [0.1 + 4.83 * k for k in range(3)]
    for x, name, below in zip(xs, ("cream", "whipped cream", "butter"), ("single drops of fat", "chains around bubbles", "lumps, and water runs off"), strict=True):
        words(c, x + wide / 2, 5.95, name)
        words(c, x + wide / 2, 0.85, below)
    for k in (0, 1):
        way(c, (xs[k] + wide + 0.12, 3.4), (xs[k + 1] - 0.12, 3.4))
        words(c, xs[k] + wide + 0.59, 3.8, "whisk", size=FINE)
    r = 0.17
    sea(c, (xs[0], low, xs[0] + wide, low + 4.1))
    for u, v, s in crowd((0, 0, wide, 4.1), [r] * 52, 0.04, 5):
        oil(c, xs[0] + u, low + v, s, width=1.2)
    x = xs[1]
    sea(c, (x, low, x + wide, low + 4.1))
    bubbles = ((0.95, 3.1, 0.62), (2.65, 3.0, 0.72), (1.75, 1.55, 0.66), (0.62, 0.85, 0.36), (3.0, 0.95, 0.46))
    taken = []
    for u, v, R in bubbles:
        c.circle((x + u, low + v), R, color=AIR, fill="white", width=0.8, layer=PLATE)
        n = int(math.pi / math.asin(r / (R + 0.06)))
        for k in range(n):
            a = 2 * math.pi * k / n + 0.2
            p = (u + (R + 0.06) * math.cos(a), v + (R + 0.06) * math.sin(a))
            if all(math.dist(p, q) > 1.75 * r for q in taken) and r < p[0] < wide - r and r < p[1] < 4.1 - r:
                taken.append(p)
    for u, v in taken:
        c.circle((x + u, low + v), r, color=PROTEIN, fill=FAT_LIGHT, width=1.1)
    x = xs[2]
    sea(c, (x, low, x + wide, low + 4.1), "white")
    sea(c, (x, low, x + wide, low + 0.75), SEA, None)
    c.segment((x, low + 0.75), (x + wide, low + 0.75), color=GREY, width=0.8)
    lump = [(0.12, 1.2), (0.5, 0.86), (1.3, 0.98), (2.1, 0.86), (3.0, 0.95), (3.58, 1.3), (3.45, 2.2), (3.6, 3.0), (3.1, 3.7), (2.2, 3.55), (1.4, 3.8), (0.6, 3.6), (0.2, 2.9), (0.32, 2.0)]
    c.polygon(spline([(x + 0.96 * u, low + v) for u, v in [*lump, lump[0]]], 8), color=FAT, fill=FAT_LIGHT, width=1.2)
    for u, v, s in crowd((0.45, 1.15, 3.3, 3.4), [0.13, 0.12, 0.11, 0.1, 0.1, 0.09, 0.09, 0.08, 0.08, 0.08, 0.07, 0.07, 0.07, 0.06], 0.14, 8):
        c.circle((x + u, low + v), s, n=20, color=WATER, fill=SEA, width=0.8)
    for u in (0.8, 1.8, 2.8):
        c.path([(x + u, low + 0.98), (x + u, low + 0.62)], color=WATER, width=1.2, arrow="->")
    rim(c, (x, low, x + wide, low + 4.1))


@figure("e3-10-bread-foam", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three boxes. Dough: small white bubbles, each closed, in a pale brown mass. Risen: the bubbles are large and lie close, with thin stretched walls. Baked: the same bubbles with darker walls, and gaps in many walls join one bubble to the next.")
def bread(c):
    page(c, FULL, 2.6)
    wide, low = 4.1, 1.35
    xs = [0.1 + 4.58 * k for k in range(3)]
    places = spread((0, 0, wide, 4.1), 19, 9)
    sea(c, (xs[0], low, xs[0] + wide, low + 4.1), DOUGH)
    rng = random.Random(2)
    for u, v in places:
        c.circle((xs[0] + u + rng.uniform(-0.12, 0.12), low + v + rng.uniform(-0.12, 0.12)), rng.uniform(0.14, 0.24), color=AIR, fill="white", width=0.9)
    for k, wall, film, edge in ((1, DOUGH, 0.13, AIR), (2, WALL, 0.17, "#8A6A35")):
        sea(c, (xs[k], low, xs[k] + wide, low + 4.1), wall)
        moved = [(xs[k] + u, low + v) for u, v in places]
        polys = cells((xs[k], low, xs[k] + wide, low + 4.1), moved, film)
        for poly in polys:
            c.polygon(soft(poly, 0.25), color=edge, fill="white", width=0.9)
        if k == 2:
            holes, group = 0, list(range(len(moved)))                  # no ring of holes, so that no piece of wall floats
            for i, p in enumerate(moved):
                for j, q in enumerate(moved[:i]):
                    d = math.dist(p, q)
                    if d < 1.12 and group[i] != group[j]:
                        group = [group[j] if g == group[i] else g for g in group]
                        m, u = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
                        a, b = 0.16, 0.13
                        c.polygon([(m[0] + s * a * u[0] - t * b * u[1], m[1] + s * a * u[1] + t * b * u[0]) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], color=None, fill="white")
                        for t in (-1, 1):
                            c.segment((m[0] - 0.09 * u[0] - t * b * u[1], m[1] - 0.09 * u[1] + t * b * u[0]), (m[0] + 0.09 * u[0] - t * b * u[1], m[1] + 0.09 * u[1] + t * b * u[0]), color=edge, width=0.9)
                        holes += 1
            assert holes > 12, holes
        rim(c, (xs[k], low, xs[k] + wide, low + 4.1))
    for x, a, b, d in zip(xs, ("dough", "risen", "baked"), ("small bubbles, closed", "the walls stretch, closed", "the walls are set and torn:"), ("", "", "air goes through"), strict=True):
        words(c, x + wide / 2, 5.95, a)
        words(c, x + wide / 2, 0.85, b)
        if d:
            words(c, x + wide / 2, 0.4, d)


@figure("e3-10-ice-cream-four-phases", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="A box 200 micrometres wide. Blue many-sided crystals of ice of about 40 micrometres, each with the letter I. One large white bubble with the letter A. Chains of small yellow drops of fat on its border and beside it, letter F. The ochre syrup, letter S, fills all the gaps. A bar shows 40 micrometres.")
def four_phases(c):
    page(c, FULL, 3.0)
    k = 13.26 / 200                                                 # cm for one micrometre
    box = (0.1, 1.45, 13.36, 7.5)
    sea(c, box, SYRUP)
    ax, ay, ar = 7.1, 4.55, 33 * k
    c.circle((ax, ay), ar, color=AIR, fill="white", width=1.0)
    rng = random.Random(5)
    where = ((1.6, 6.05, 21), (1.6, 3.05, 20), (3.82, 5.0, 17), (3.95, 2.55, 14), (10.6, 6.0, 20), (12.3, 4.0, 15), (10.35, 3.0, 18), (12.55, 6.35, 9), (12.55, 2.15, 8.5), (4.35, 6.85, 7.5))
    sizes = []
    for u, v, r in where:
        assert math.hypot(u - ax, v - ay) > ar + r * k * 0.93, (u, v)
        n = rng.choice((6, 7))
        turn = rng.uniform(0, 1)
        poly = [(u + r * k * rng.uniform(0.9, 1.05) * math.cos(turn + 2 * math.pi * j / n), v + r * k * rng.uniform(0.88, 1.0) * math.sin(turn + 2 * math.pi * j / n)) for j in range(n)]
        poly = [(min(max(a, 0.16), 13.3), min(max(b, 1.52), 7.44)) for a, b in poly]
        c.polygon(soft(poly, 0.14), color=WATER, fill=ICE, width=1.2)
        words(c, u, v, "I")
        sizes.append(2 * r)
    assert 25 < sum(sizes) / len(sizes) < 45
    fat = 0.075                                                     # a little more than 1 micrometre in radius
    for a in np.arange(0, 360, 4.2):
        if int(a / 4.2) % 9 < 7:
            t = math.radians(a)
            c.circle((ax + (ar + 0.03 + 0.03 * math.sin(3 * a)) * math.cos(t), ay + (ar + 0.03 + 0.03 * math.sin(3 * a)) * math.sin(t)), fat, n=14, color=FAT, fill="#FACC15", width=0.6)
    for a0, n, bend in ((60, 7, 0.5), (118, 6, -0.4), (222, 5, 0.5), (252, 5, -0.5), (292, 7, 0.5)):
        x, y, t = ax + (ar + 0.17) * math.cos(math.radians(a0)), ay + (ar + 0.17) * math.sin(math.radians(a0)), math.radians(a0)
        for _ in range(n):
            c.circle((x, y), fat, n=14, color=FAT, fill="#FACC15", width=0.6)
            x, y, t = x + 1.95 * fat * math.cos(t), y + 1.95 * fat * math.sin(t), t + bend * 0.7
    words(c, ax, ay, "A")
    words(c, 5.7, 1.85, "F")
    c.segment((5.85, 1.95), (6.32, 2.32), color=GREY, width=0.7)
    words(c, 9.85, 4.5, "S")
    c.segment((0.1, 0.95), (0.1 + 40 * k, 0.95), color=INK, width=2.4)
    words(c, 0.1 + 40 * k + 0.15, 0.95, "40 µm", pos="right")
    words(c, 13.36, 0.95, "I ice, A air, F fat, S syrup", pos="left")
    words(c, 13.36, 0.42, "a drawing, to scale; the crystals of a real product have many sizes", pos="left", size=FINE)


def sample(c, x, y, wide, high, what):
    """A small box that shows what is in pieces and what is outside."""
    box = (x, y, x + wide, y + high)
    inner = (0, 0, wide, high)
    if what in ("milk", "cream"):
        sea(c, box)
        for u, v, r in crowd(inner, [0.11] * (5 if what == "milk" else 27), 0.05, 4):
            oil(c, x + u, y + v, r, width=1.0)
    elif what == "mayonnaise":
        sea(c, box)
        for poly in cells(box, spread(box, 26, 3), 0.05):
            c.polygon(soft(poly), color=PROTEIN, fill=FAT_LIGHT, width=1.0)
    elif what == "butter":
        sea(c, box, FAT_LIGHT)
        for u, v, r in crowd(inner, [0.12, 0.11, 0.1, 0.1, 0.09, 0.09, 0.08, 0.08, 0.08, 0.07, 0.07, 0.07, 0.06, 0.06], 0.08, 6):
            c.circle((x + u, y + v), r, n=20, color=WATER, fill=SEA, width=0.8)
    elif what in ("beaten egg white", "whipped cream"):
        sea(c, box, SEA)
        drops, _ = touching(box, [0.27, 0.24, 0.22, 0.25] * 5, 4)
        for u, v, r in drops:
            if what == "beaten egg white":
                c.circle((u, v), r - 0.02, n=30, color=PROTEIN, fill="white", width=1.8)
            else:
                c.circle((u, v), r - 0.06, n=30, color=AIR, fill="white", width=0.6)
                m = 10
                for k in range(m):
                    a = 2 * math.pi * k / m
                    c.circle((u + (r - 0.06) * math.cos(a), v + (r - 0.06) * math.sin(a)), 0.05, n=10, color=FAT, fill="#FACC15", width=0.4)
    elif what == "bread":
        sea(c, box, WALL)
        for poly in cells(box, spread(box, 15, 8), 0.12):
            c.polygon(soft(poly), color="#8A6A35", fill="white", width=0.7)
    elif what == "ice cream":
        sea(c, box, SYRUP)
        for u, v, r in crowd(inner, [0.34, 0.27, 0.26, 0.24, 0.22, 0.2, 0.17], 0.05, 3):
            if r == 0.34:
                c.circle((x + u, y + v), r, n=30, color=AIR, fill="white", width=0.8)
                for k in range(12):
                    a = 2 * math.pi * k / 12
                    c.circle((x + u + r * math.cos(a), y + v + r * math.sin(a)), 0.05, n=10, color=FAT, fill="#FACC15", width=0.4)
            else:
                c.polygon([(x + u + r * math.cos(6 * u + math.pi * k / 3), y + v + r * math.sin(6 * u + math.pi * k / 3)) for k in range(6)], color=WATER, fill=ICE, width=0.8)
    rim(c, box)


@figure("e3-10-summary-soft-foods", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Eight cards, each with a small box that shows the pieces and what is outside. Milk, cream and mayonnaise: fat in water, held by skins, in mayonnaise also by the crowd. Butter: water in fat, held by crystals of fat. "
            "Beaten egg white: air in water, held by a net of protein. Whipped cream: air and fat in water, held by a net of joined drops. Bread: air in a set wall. Ice cream: ice, air and fat in syrup.")
def soft_foods(c):
    page(c, FULL, 3.55)
    rows = (("milk", "fat in water", "skins"), ("cream", "fat in water", "skins"), ("mayonnaise", "oil in water", "skins, the crowd"), ("butter", "water in fat", "crystals of fat"),
            ("beaten egg white", "air in water", "net of protein"), ("whipped cream", "air, fat in water", "net of joined fat"), ("bread", "air in a wall", "the wall has set"), ("ice cream", "ice, air, fat in syrup", "ice, net of fat"))
    for k, (name, where, holds) in enumerate(rows):
        x, y = 0.1 + 3.38 * (k % 4), 4.6 - 4.45 * (k // 4)
        card(c, x, y, x + 3.12, y + 4.3)
        words(c, x + 1.56, y + 3.98, name)
        sample(c, x + 0.3, y + 1.35, 2.52, 2.3, name)
        words(c, x + 1.56, y + 0.93, where, size=FINE)
        words(c, x + 1.56, y + 0.4, holds, size=FINE, color=PROTEIN)
