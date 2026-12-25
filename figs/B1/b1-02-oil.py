"""B1, Chapter 2: oil and water. Drops that join, three views, the ways of one water, who gains, and molecules with an oily side."""
import math

import numpy as np
from _b1 import OILY, RIGHT, STRUT, WATER, WRONG, cross, hook, page, tint
from _b1_02 import CUT, RADIUS, arrow, bar, bond, hydrogens, reached, water, write, zigzag
from chb.figlib import FULL, figure
from chb.figlib.molecules import skeletal, structure
from chb.figlib.tikz import MAIN

COLOURS = "real"
GREY, FAT, EDGE, POOL = "#6B7280", "#F2C84B", "#A16207", tint(WATER, 0.72)


def words(c, p, t, color="mutedtext", pos="center", gap=0, **kw):
    c.text(p, t if t.startswith("$") else STRUT + t, pos=pos, color=color, gap=gap, **kw)


def joined(n, seed=5):
    """Drops as (x, y, radius) in a frame of 1 by 1. The two with the smallest gap join until n are left. Their area is kept."""
    rng = np.random.default_rng(seed)
    drops = [np.array([0.14 + 0.24 * (k % 4) + rng.uniform(-0.03, 0.03), 0.14 + 0.24 * (k // 4) + rng.uniform(-0.03, 0.03), rng.uniform(0.045, 0.082)])
             for k in range(16)]
    while len(drops) > n:
        _, i, j = min((math.dist(a[:2], b[:2]) - a[2] - b[2], i, j) for i, a in enumerate(drops) for j, b in enumerate(drops) if i < j)
        a, b = drops[i], drops[j]
        r = math.hypot(a[2], b[2])
        at = (a[:2] * a[2] ** 2 + b[:2] * b[2] ** 2) / r ** 2
        drops = [d for k, d in enumerate(drops) if k not in (i, j)] + [np.array([*at, r])]
    return drops


@figure("b1-02-opening-drops-join", size=(FULL, 1.75), kind="drawing",
        alt="Four square pictures of water from above with yellow drops of oil. From left to right there are 16, 7, 3 and 1 drops. The drops get "
            "larger, and the length of all edges together falls from 100 to 27 percent.")
def opening(c):
    page(c, FULL, 1.75)
    side, step, y = 2.95, 3.48, 1.05
    area, first = None, None
    for k, n in enumerate((16, 7, 3, 1)):
        x, drops = 0.05 + k * step, joined(n)
        a, edge = sum(d[2] ** 2 for d in drops), sum(d[2] for d in drops)
        area, first = area or a, first or edge
        assert len(drops) == n and abs(a / area - 1) < 1e-9
        c.rounded_rect(x, y, x + side, y + side, 0.1, fill=POOL, color=WATER, width=0.8)
        for u, v, r in drops:
            c.circle((x + side * u, y + side * v), side * r, n=48, fill=FAT, color=EDGE, width=1.0)
            c.circle((x + side * (u - 0.35 * r), y + side * (v + 0.35 * r)), 0.2 * side * r, n=20, fill="#FBE9B0", color=None)
        words(c, (x + side / 2, 0.62), "1 drop" if n == 1 else f"{n} drops", "ink")
        words(c, (x + side / 2, 0.18), f"edge {100 * edge / first:.0f} \\%")
        if k:
            arrow(c, (x - 0.47, y + side / 2), (x - 0.08, y + side / 2), GREY)


def coat(centres, big, small, gaps):
    """The places of the waters that touch the balls, without those that another ball would cover. gaps is how many steps go round one ball."""
    out = []
    for i, (x, y) in enumerate(centres):
        for k in range(gaps):
            a = 2 * math.pi * k / gaps
            p = (x + (big + small) * math.cos(a), y + (big + small) * math.sin(a))
            if all(math.dist(p, q) >= big + small - 1e-6 for j, q in enumerate(centres) if j != i):
                out.append((p, math.degrees(a)))
    return out


def free_places(n, box, balls, big, small, taken, seed):
    """n places in the box that touch nothing."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(200000):
        p = (rng.uniform(box[0], box[1]), rng.uniform(box[2], box[3]))
        if all(math.dist(p, q) > big + 2.6 * small for q in balls) and all(math.dist(p, q) > 2.25 * small for q in taken + out):
            out.append(p)
            if len(out) == n:
                return out
    raise RuntimeError(len(out))


BIG, SMALL = 0.78, 0.2
TOTAL = 40


def pair(c, x, y, w, h, apart, seed):
    """Two oily balls with their coat of water. Gives the number of waters at the oil."""
    c.rounded_rect(x, y, x + w, y + h, 0.12, fill=tint(WATER, 0.88), color="muted", width=0.7)
    d = (BIG + 0.66) if apart else BIG
    balls = [(x + w / 2 - d, y + h / 2), (x + w / 2 + d, y + h / 2)]
    if apart:
        near = coat(balls, BIG, SMALL, 13)
    else:                                                    # two of them touch both balls
        low = math.degrees(math.acos(BIG / (BIG + SMALL)))
        near = []
        for (u, v), s in zip(balls, (1, -1)):
            for k in range(11):
                a = low + (360 - 2 * low) * k / 10
                if s < 0:
                    if k in (0, 10):
                        continue
                    a = 180 - a
                near.append(((u + (BIG + SMALL) * math.cos(math.radians(a)), v + (BIG + SMALL) * math.sin(math.radians(a))), a))
    rest = free_places(TOTAL - len(near), (x + 0.32, x + w - 0.32, y + 0.32, y + h - 0.32), balls, BIG, SMALL, [p for p, _ in near], seed)
    rng = np.random.default_rng(seed + 1)
    for p in rest:
        water(c, *p, 1.65, rng.uniform(0, 360), fade=0.62)
    for k, (p, a) in enumerate(near):
        water(c, *p, 1.65, a + (72 if k % 2 else -72))
    for p in balls:
        c.circle(p, BIG, n=60, fill=tint(OILY, 0.55), color=OILY, width=1.1)
    return len(near)


@figure("b1-02-who-gains-what", size=(FULL, 2.25), kind="particles",
        alt="Two frames with two oily balls and forty molecules of water each. Left, the balls are apart, and 26 dark molecules stand at them. Right, "
            "the balls touch, and 20 dark molecules stand at them. The other molecules are pale.")
def gains(c):
    page(c, FULL, 2.25)
    w, h = 6.25, 4.5
    for x, apart, n, t in ((0.05, True, 26, "26 at the oil, 14 free"), (7.16, False, 20, "20 at the oil, 20 free")):
        got = pair(c, x, 1.1, w, h, apart, 3)
        assert got == n and str(TOTAL - n) in t, got
        words(c, (x + w / 2, 0.55), t, "ink")
    arrow(c, (6.42, 3.35), (7.05, 3.35), GREY, 1.8)


def ways(c, x, y, wall):
    """One water with six directions, sixty degrees apart. A wall on the right takes three of them."""
    n = 0
    for k in range(6):
        a = math.radians(60 * k)
        u = (math.cos(a), math.sin(a))
        lost = wall and u[0] > 0.1
        p, q = (x + 0.52 * u[0], y + 0.52 * u[1]), (x + 1.3 * u[0], y + 1.3 * u[1])
        if lost:
            c.segment(p, (x + 0.85 * u[0], y + 0.85 * u[1]), color=WRONG, width=1.2, dash="dashed")
            cross(c, x + 1.0 * u[0], y + 1.0 * u[1], 0.12)
        else:
            n += 1
            arrow(c, p, q, RIGHT, 1.8)
            water(c, x + 1.75 * u[0], y + 1.75 * u[1], 2.4, math.degrees(a) + (60 if k % 2 else -40), fade=0.62)
    water(c, x, y, 2.9, 128)
    return n


@figure("b1-02-ways-of-a-water", size=(FULL, 2.1), kind="particles",
        alt="Left, a molecule of water with six arrows, sixty degrees apart, and a pale molecule of water at the end of each. Below stands 6 ways. "
            "Right, the same molecule with an oily wall on its right side. Three arrows point away from the wall. Three directions that would "
            "point into the wall are crossed out. Below stands 3 ways.")
def cage(c):
    page(c, FULL, 2.1)
    y, h = 0.95, 4.3
    for x, wall in ((0.05, False), (6.9, True)):
        c.rounded_rect(x, y, x + 6.5, y + h, 0.12, fill=tint(WATER, 0.88), color="muted", width=0.7)
        if wall:
            c.polygon([(x + 4.3, y + 0.03), (x + 6.4, y + 0.03), (x + 6.47, y + 0.1), (x + 6.47, y + h - 0.1), (x + 6.4, y + h - 0.03),
                       (x + 4.3, y + h - 0.03)], fill=tint(OILY, 0.6), color=OILY, width=0.9)
            words(c, (x + 5.55, y + h / 2), "oil", "ink")
        n = ways(c, x + 3.25, y + h / 2, wall)
        assert n == (3 if wall else 6)
        words(c, (x + 3.25, 0.45), f"{n} ways", "ink")


@figure("b1-02-three-views-oil-and-water", size=(FULL, 2.3), kind="drawing",
        alt="Three frames. In the bowl: two round drops of oil, and below them one larger drop. Among the molecules: water beside an oily edge, and the "
            "molecules at the edge lie along it. In numbers: ten molecules of water have 59,049 ways at the oil and 60,466,176 ways in the open.")
def views(c):
    page(c, FULL, 2.3)
    w, h, y, step = 4.3, 4.55, 0.75, 4.53
    for k, t in enumerate(("in the bowl", "among the molecules", "in numbers")):
        words(c, (0.05 + k * step + w / 2, 0.35), t, "ink")
    # the bowl, before and after
    x = 0.05
    c.rounded_rect(x, y, x + w, y + h, 0.12, fill=POOL, color=WATER, width=0.8)
    a, b = 0.62, 0.78
    for p, r in (((x + 1.3, y + 3.45), a), ((x + 2.85, y + 3.45), b), ((x + w / 2, y + 1.2), math.hypot(a, b))):
        c.circle(p, r, n=60, fill=FAT, color=EDGE, width=1.0)
        c.circle((p[0] - 0.35 * r, p[1] + 0.35 * r), 0.2 * r, n=20, fill="#FBE9B0", color=None)
    arrow(c, (x + 0.55, y + 2.6), (x + 0.55, y + 1.75), GREY, 1.6)
    # the edge of the oil
    x += step
    c.rounded_rect(x, y, x + w, y + h, 0.12, fill=tint(WATER, 0.88), color="muted", width=0.7)
    for i in range(4):
        for u, v in zigzag(x + 0.28 + (i % 2) * 0.1, y + 0.32 + 0.36 * i, 9, 0.5):
            c.circle((u, v), 0.21, n=30, fill=tint(OILY, 0.55), color=OILY, width=0.7)
    rng = np.random.default_rng(4)
    for i in range(3):
        for j in range(6 if i % 2 == 0 else 5):
            p = (x + 0.42 + 0.69 * j + 0.34 * (i % 2), y + 2.22 + 0.78 * i)
            if i == 0:
                water(c, *p, 1.75, 180 * (j % 2) + 25 * (1 if j % 2 else 1))
            else:
                water(c, *p, 1.75, rng.uniform(0, 360), fade=0.55)
    # the count
    x += step
    c.rounded_rect(x, y, x + w, y + h, 0.12, color="muted", width=0.7)
    assert 3 ** 10 == 59049 and 6 ** 10 == 60466176
    words(c, (x + w / 2, y + 4.1), "ten molecules of water")
    for v, t, a, b, colour in ((3.1, "at the oil", "3^{10}", "59,049", OILY), (1.25, "in the open", "6^{10}", "60,466,176", "#1D6FA5")):
        words(c, (x + w / 2, y + v), t, colour)
        c.label((x + w / 2, y + v - 0.5), rf"{a} = \text{{{b}}}", pos="center")
    words(c, (x + w / 2, y + 0.3), "ways in all")


@figure("b1-02-error-oil-repels", size=(0.95 * FULL, 1.55), kind="drawing",
        alt="Left, a round ball of oil that touches the surface of the water at one point, with a cross. Right, a wide and thin film of oil that lies on "
            "the water, with a hook.")
def error(c):
    page(c, 0.95 * FULL, 1.55)
    w = 0.95 * 2.54 * FULL
    for x, wrong in ((0.05, True), (w / 2 + 0.2, False)):
        side = w / 2 - 0.25
        bar(c, x, 0.75, side, 1.35, WATER, POOL, 0.8)
        mid = x + side / 2
        if wrong:
            c.circle((mid, 2.1 + 0.62), 0.62, n=60, fill=FAT, color=EDGE, width=1.0)
            cross(c, x + side - 0.45, 3.4)
        else:
            t = np.linspace(0, math.pi, 60)
            half = 2.55
            c.polygon([(mid + half * math.copysign(abs(math.cos(a)) ** 0.5, math.cos(a)), 2.1 + 0.15 * math.sin(a)) for a in t]
                      + [(mid - half, 2.1), (mid + half, 2.1)], fill=FAT, color=EDGE, width=1.0)
            hook(c, x + side - 0.45, 3.4)
        words(c, (mid, 0.32), "if they repelled each other" if wrong else "what is seen", "ink")


@figure("b1-02-check-which-side", size=(0.95 * FULL, 2.5), kind="structure",
        alt="Four line drawings. A: a chain of eleven carbon atoms that ends in NH3 plus. B: three carbon atoms, each with an OH. C: a chain of seven carbon "
            "atoms that ends in one OH. D: a chain of seven carbon atoms and nothing else.")
def which(c):
    page(c, 0.95 * FULL, 2.5)
    for k, (x, y) in {"A": (0.35, 5.2), "B": (8.3, 5.2), "C": (0.35, 1.95), "D": (8.3, 1.95)}.items():
        c.text((x, y + 0.75), k, pos="center", color="ink")
    b = 0.62
    p = zigzag(0.75, 4.2, 12, b)                             # A
    c.path(p[:11], color="ink", width=1.2)
    bond(c, p[10], p[11], cut=(0, CUT), width=1.2)
    write(c, p[11], "NH3+")
    p = zigzag(9.25, 4.55, 3, 0.72, up=False)                # B: glycerol
    c.path(p, color="ink", width=1.2)
    for q, d, left in ((p[0], (-0.62, -0.36), True), (p[1], (0, -0.72), False), (p[2], (0.62, -0.36), False)):
        e = (q[0] + d[0], q[1] + d[1])
        bond(c, q, e, cut=(0, CUT), width=1.2)
        write(c, e, "OH", left)
    p = zigzag(0.75, 1.0, 8, b)                              # C
    c.path(p[:7], color="ink", width=1.2)
    bond(c, p[6], p[7], cut=(0, CUT), width=1.2)
    write(c, p[7], "OH")
    c.path(zigzag(8.7, 1.0, 7, b), color="ink", width=1.2)   # D


@figure("b1-02-problem-soap-side", size=(FULL, 2.75), kind="structure",
        alt="Three line drawings. a: a chain of sixteen carbon atoms, and the last one carries two oxygen atoms and a minus charge. b: a ring of five "
            "carbon atoms and one oxygen, with five OH groups. c: four rings side by side with a branched tail of eight carbon atoms and a single OH group.")
def sides(c):
    page(c, FULL, 2.75)
    b = 0.44
    p = zigzag(0.35, 5.35, 16, b)
    c.path(p, color="ink", width=1.1)
    end, up = p[-1], (p[-1][0], p[-1][1] + 0.5)
    bond(c, end, up, 2, (0, CUT))
    write(c, up, "O")
    e = (end[0] + b * math.cos(math.radians(30)), end[1] - b * math.sin(math.radians(30)))
    bond(c, end, e, cut=(0, CUT))
    write(c, e, "O-")
    skeletal(c, structure("structures/beta-d-glucose.yaml"), at=(1.6, 1.1), bond=0.62)
    skeletal(c, structure("structures/cholesterol.yaml"), at=(11.6, 2.1), bond=0.55)
    for t, q in (("(a)", (0.55, 6.5)), ("(b)", (0.55, 3.9)), ("(c)", (7.0, 6.5))):
        words(c, q, t, "ink")


def isobutane():
    """The atoms of (CH3)3CH in nm, with the CH along +z."""
    b, a = 0.153, math.radians(111)
    rho = 2 * b * math.sin(a / 2) / math.sqrt(3)
    z = -math.sqrt(b * b - rho * rho)
    p = [(0.0, 0.0, 0.0)] + [(rho * math.cos(2 * math.pi * k / 3), rho * math.sin(2 * math.pi * k / 3), z) for k in range(3)]
    return hydrogens(p, [[1, 2, 3], [0], [0], [0]])[0]


def shadow(c, atoms, x, y, scale, colour, k=0.55):
    """The outline of a molecule with the real size of its atoms, seen along y, with small dots for the carbons."""
    for wide, fill in ((1.0, colour), (0.0, tint(colour, k))):
        for s, (u, _, w) in atoms:
            c.circle((x + scale * u, y + scale * w), scale * RADIUS[s] + 0.03 * wide, n=40, fill=fill, color=None, layer=MAIN)
    for s, (u, _, w) in atoms:
        if s == "C":
            c.circle((x + scale * u, y + scale * w), 0.06, n=16, fill=colour, color=None)


@figure("b1-02-problem-two-leucines", size=(0.9 * FULL, 2.15), kind="particles",
        alt="Three pictures. Left, two oily molecules apart, hidden 0. Middle, the two touch with their broad sides, hidden 1.0 nm² together. Right, one "
            "of them in the middle of six others, hidden 2.39 nm² for this one.")
def leucines(c):
    page(c, 0.9 * FULL, 2.15)
    one = isobutane()
    turned = [(s, (x, -y, -z)) for s, (x, y, z) in one]
    area = reached(one)
    assert round(area, 2) == 2.39, area

    def gap(d):
        return min(math.dist(p, (q[0], q[1], q[2] - d)) - RADIUS[s] - RADIUS[t] for s, p in one for t, q in turned)
    low, high = 0.0, 2.0
    for _ in range(40):
        m = (low + high) / 2
        low, high = (m, high) if gap(m) < 0 else (low, m)
    both = one + [(s, (x, y, z - high)) for s, (x, y, z) in turned]
    lost = 2 * area - reached(both)
    assert 0.95 <= lost <= 1.05, lost
    s, y = 2.0, 3.2
    for x, t in ((1.75, "0"), (5.75, "1.0 nm²"), (10.1, "2.39 nm²")):
        words(c, (x, 0.75), "hidden:")
        words(c, (x, 0.28), t, "ink")
    shadow(c, one, 1.75, y + 1.15, s, OILY)
    shadow(c, turned, 1.75, y - 1.05, s, OILY)
    shadow(c, one, 5.75, y + high * s / 2, s, OILY)
    shadow(c, turned, 5.75, y - high * s / 2, s, OILY)
    for k in range(6):
        a = math.radians(60 * k + 30)
        flip = one if k % 2 else turned
        shadow(c, flip, 10.1 + 1.18 * math.cos(a), y + 0.1 + 1.18 * math.sin(a), s, GREY, 0.72)
    shadow(c, one, 10.1, y + 0.2, s, OILY)


