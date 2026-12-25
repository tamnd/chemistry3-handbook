"""B1, Chapter 13, Sections 3, 6 and 8 and the opening: chains with soap, the gel with its ladder, a band that hides a second one, and the gel room."""

import math

import numpy as np
from _b1 import OILY, PROTEIN, WRONG, badge, page, tint
from _b1_13 import BLUE, GEL, GREY, LADDER, ORDER, SOUP, STEPS, after, band, bar, blue, body, lane, lines, mass, place, slab, words
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

COLOURS = "real"
W = FULL * 2.54
WATER = "#DCEBF7"


def threads(c, x0, y0, w, h, n=26, seed=2, color="#94A3B8", width=0.7):
    """A net of thin threads in a frame."""
    rng = np.random.default_rng(seed)
    for k in range(n):
        up = k % 2
        u = (k + 0.5) / n
        a, b = (x0, y0 + h * u) if up else (x0 + w * u, y0), (x0 + w, y0 + h * u) if up else (x0 + w * u, y0 + h)
        pts = []
        for j in range(9):
            t = j / 8
            d = rng.uniform(-0.17, 0.17)
            x, y = a[0] + (b[0] - a[0]) * t + (0 if up else d), a[1] + (b[1] - a[1]) * t + (d if up else 0)
            pts.append((min(max(x, x0), x0 + w), min(max(y, y0), y0 + h)))
        c.path(pts, color=color, width=width)


def worm(c, x, y, length, seed, color=PROTEIN, width=2.2, slope=0.0):
    """A chain with detergent that lies across, a little bent."""
    rng = np.random.default_rng(seed)
    p, q = rng.uniform(0, 6.28, 2)
    pts = [(x + length * (t - 0.5), y + slope * (t - 0.5) + 0.09 * math.sin(4.5 * length * (t - 0.5) + p) + 0.05 * math.sin(8 * t + q)) for t in np.linspace(0, 1, 40)]
    c.path(pts, color=color, width=width)


@figure("b1-13-three-views-a-band", size=(FULL, 2.65), kind="three-views",
        alt="Three panels. Seen: a clear slab of gel with one blue band 34.0 millimetres below the start line. Molecules: a net of threads with long chains that "
            "are held near the top and six short chains of equal length side by side farther down. Counted: a straight falling line; 34.0 millimetres on it "
            "belong to 26.6 thousand grams per mole.")
def views(c):
    page(c, FULL, 2.65)
    for x, t in ((2.0, "seen"), (6.5, "the molecules"), (11.1, "counted")):
        words(c, (x, 6.4), t, "ink", "center", 0)
    top, step = 5.6, 0.098
    slab(c, 1.0, 3.0, top, step)
    c.segment((1.45, top), (2.55, top), color="muted", width=0.9)
    band(c, 2.0, top - step * 34.0, 1.05, 0.75, 0.13)
    c.arrow((0.65, top), (0.65, top - step * 34.0), color="mutedtext", width=0.9)
    words(c, (0.1, 0.25), "34.0 mm", "ink", gap=0)
    x0, y0, w, h = 4.4, 0.7, 4.2, 5.08
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=GEL, color="#94A3B8", width=0.8)
    threads(c, x0, y0, w, h)
    for k, (x, y, n) in enumerate(((5.6, 5.1, 2.1), (7.3, 4.6, 2.2), (6.0, 3.95, 1.9))):
        worm(c, x, y, n, k + 1, GREY)
    for k in range(6):
        worm(c, x0 + 0.5 + (k % 3) * 1.55 + 0.1 * (k // 3), 2.25 - 0.42 * (k // 3), 0.72, 11 + k)
    c.arrow((8.95, 4.6), (8.95, 1.9), color="mutedtext", width=0.9)

    def g(d, m):
        return (10.0 + 3.1 * d / 50, 1.25 + 4.2 * (math.log10(m) - 1) / 1.5)
    c.segment(g(0, 10), g(50, 10), color="ink", width=1.0)
    c.segment(g(0, 10), (10.0, 5.6), color="ink", width=1.0)
    for t in (0, 20, 40):
        c.text((g(t, 10)[0], 1.2), str(t), pos="below", gap=3)
    for m in (10, 30, 100, 300):
        c.segment(g(0, m), (9.9, g(0, m)[1]), color="ink", width=0.8)
        c.text((9.92, g(0, m)[1]), str(m), pos="left", gap=2)
    c.segment(g(6.2, mass(6.2)), g(46.1, mass(46.1)), color=PROTEIN, width=1.6)
    p = g(34.0, 26.6)
    c.path([(p[0], 1.25), p, (10.0, p[1])], color=BLUE, width=1.0, dash="dashed")
    c.circle(p, 0.08, fill=BLUE, color=None)
    words(c, (p[0] + 0.05, p[1] + 0.15), "26.6", BLUE, "above right", 0)
    words(c, (11.55, 0.35), "distance, mm", pos="center", gap=0)
    words(c, (9.65, 5.85), "thousand g/mol", gap=0)
    assert f"{mass(34.0):.1f}" == "26.6"


@figure("b1-13-soap-makes-rods", size=(FULL, 2.4), kind="particles",
        alt="Left, a chain folded into a ball with three plus and two minus charges. An arrow with the word SDS. Right, the same chain stretched out, with short "
            "oily tails lying on it from both sides, each with a minus charge at its outer end, 22 in all.")
def rods(c):
    page(c, FULL, 2.4)
    body(c, "", 2.1, 3.1, 1.35, PROTEIN, letter=False)
    t = np.linspace(0, 1, 260)
    knot = [(2.1 + 0.98 * math.sin(2 * math.pi * 3 * u + 0.4) * (0.75 + 0.25 * math.cos(2 * math.pi * 5 * u)),
             3.1 + 0.98 * math.cos(2 * math.pi * 4 * u) * (0.8 + 0.2 * math.sin(2 * math.pi * 2 * u))) for u in t]
    c.path(knot, color=PROTEIN, width=1.6)
    for kind, a in (("plus", 20), ("plus", 100), ("minus", 150), ("plus", 230), ("minus", 310)):
        badge(c, kind, 2.1 + 1.33 * math.cos(math.radians(a)), 3.1 + 1.33 * math.sin(math.radians(a)), 0.17)
    words(c, (2.1, 5.45), "folded, few charges", "ink", "center", 0)
    c.arrow((4.0, 3.1), (5.3, 3.1), color="ink", width=1.3)
    words(c, (4.65, 3.1), "SDS", "ink", "above", 3)
    words(c, (4.65, 3.1), "warm", pos="below", gap=3)
    x0, x1 = 5.8, 13.0

    def y(x):
        return 3.1 + 0.16 * math.sin(2.3 * x)
    c.path([(x, y(x)) for x in np.linspace(x0, x1, 120)], color=PROTEIN, width=2.4)
    n = 11
    for k in range(n):
        for s in (1, -1):
            x = x0 + 0.35 + (x1 - x0 - 0.7) * (k + (0.25 if s < 0 else 0)) / (n - 0.75)
            c.path([(x + 0.06 * (-1) ** j, y(x) + s * (0.12 + 0.13 * j)) for j in range(8)], color=OILY, width=1.2)
            badge(c, "minus", x, y(x) + s * 1.2, 0.17)
    words(c, ((x0 + x1) / 2, 5.45), "a rod, minus charges all along it", "ink", "center", 0)
    c.segment((6.6, 0.75), (7.2, 0.75), color=PROTEIN, width=2.4)
    words(c, (7.2, 0.75), "the chain", gap=4)
    c.segment((9.6, 0.75), (10.2, 0.75), color=OILY, width=1.4)
    words(c, (10.2, 0.75), "oily tail of SDS", gap=4)


def scale(c, x0, x1, top, step, right=True):
    """A ruler in millimetres beside the gel."""
    for d in range(0, 51, 10):
        c.segment((x0, top - step * d), (x1, top - step * d), color="muted", width=0.7)
        c.text((x0 if not right else x1, top - step * d), str(d), pos="right" if right else "left", gap=2)


@figure("b1-13-ladder-line", size=(FULL, 3.55), kind="graph",
        alt="Left, a gel with six lanes. The ladder has ten bands from 250 to 10 kDa. The soup has a dark band near 150 and more at 110, 36, 30 and 26.6. After the sieve "
            "for charge the bands of 110 and 36 are dark, after oil that of 110, after the partner bands at 110 and 30 are left, and after size one at 30. Right, the "
            "logarithm of the mass against the distance: ten rungs on a falling straight line.")
def ladder(c):
    page(c, FULL, 3.55)
    top, step, x0, d = 7.35, 0.128, 0.95, 1.02
    slab(c, x0, x0 + 6 * d + 0.1, top, step)
    names = ("L", "soup", "charge", "oil", "partner", "size")
    for i, n in enumerate(names):
        x = x0 + 0.05 + (i + 0.5) * d
        words(c, (x, top + 0.45), n, "ink", "center", 0)
        c.segment((x - 0.38, top), (x + 0.38, top), color="muted", width=0.8)
        if i == 0:
            lane(c, x, top, step, 0.76, [(m, 0.35) for m in LADDER])
        else:
            s = STEPS[i - 1]
            all_ = sum(s.values())
            lane(c, x, top, step, 0.76, sorted([(SOUP[p][5], s[p] / all_) for p in s], key=lambda b: b[1]))
    for m in LADDER:
        c.text((x0, top - step * place(m)), str(m), pos="left", gap=2)
    words(c, (0.0, top + 0.45), "kDa", gap=0)

    def g(q, m):
        return (8.6 + 4.5 * q / 50, 1.15 + 5.7 * (math.log10(m) - 1) / 1.5)
    c.segment(g(0, 10), g(50, 10), color="ink", width=1.0)
    c.segment(g(0, 10), (8.6, 7.1), color="ink", width=1.0)
    for t in range(0, 51, 10):
        c.segment(g(t, 10), (g(t, 10)[0], 1.05), color="ink", width=0.8)
        c.text((g(t, 10)[0], 1.07), str(t), pos="below", gap=3)
    for m in (10, 20, 50, 100, 200):
        c.segment(g(0, m), g(50, m), color="light", width=0.7)
        c.text((8.5, g(0, m)[1]), str(m), pos="left", gap=2)
    c.segment(g(place(250), 250), g(place(10), 10), color=PROTEIN, width=1.4)
    for m in LADDER:
        c.circle(g(place(m), m), 0.08, fill=BLUE, color=None)
    words(c, (10.85, 0.3), "distance, mm", pos="center", gap=0)
    words(c, (8.0, 7.4), "mass, kDa", gap=0)
    assert ORDER == ("charge", "oil", "partner", "size")


@figure("b1-13-check-read-band", size=(0.75 * FULL, 2.9), kind="graph",
        alt="A gel with two lanes and a ruler from 0 to 50 millimetres. The ladder has bands with their masses 250, 150, 100, 75, 50, 37, 25, 20, 15 and 10 kDa. The "
            "sample has one band beside the rung of 50 and one between those of 37 and 25, nearer to 25.")
def read_band(c):
    page(c, 0.75 * FULL, 2.9)
    top, step = 6.55, 0.12
    slab(c, 1.5, 5.6, top, step)
    for x, n in ((2.5, "ladder"), (4.6, "sample")):
        words(c, (x, top + 0.45), n, "ink", "center", 0)
        c.segment((x - 0.6, top), (x + 0.6, top), color="muted", width=0.8)
    lane(c, 2.5, top, step, 1.2, [(m, 0.35) for m in LADDER])
    lane(c, 4.6, top, step, 1.2, [(mass(26.2), 0.6), (mass(33.0), 0.45)])
    for m in LADDER:
        c.text((1.5, top - step * place(m)), str(m), pos="left", gap=3)
    words(c, (0.2, top + 0.45), "kDa", gap=0)
    c.segment((6.3, top), (6.3, top - 50 * step), color="muted", width=0.9)
    for q in range(0, 51, 10):
        c.segment((6.3, top - step * q), (6.5, top - step * q), color="muted", width=0.8)
        c.text((6.5, top - step * q), f"{q}", pos="right", gap=3)
    words(c, (6.2, top + 0.45), "mm", gap=0)


@figure("b1-13-error-one-band-is-pure", size=(FULL, 2.6), kind="graph",
        alt="Left, a lane of a gel with one sharp blue band. A small square around the band leads to the right. There the place from 30 to 34.5 millimetres is spread out: "
            "the blue you see is one hill, and below it lie two hills, a large one for D at 32.0 and one for T at 32.5 millimetres, with 72 and 27 percent.")
def one_band(c):
    page(c, FULL, 2.6)
    end = after(("charge", "charge", "oil", "oil", "size", "size"))[-1]
    all_ = sum(end.values())
    share = {p: v / all_ for p, v in end.items()}
    assert (round(100 * share["D"]), round(100 * share["T"])) == (72, 27)
    top, step = 5.75, 0.105
    slab(c, 0.9, 2.7, top, step)
    c.segment((1.2, top), (2.4, top), color="muted", width=0.9)
    y = top - step * (place(30.0) + place(31.2)) / 2
    band(c, 1.8, y, 1.2, 0.95, 0.13)
    c.polygon([(1.05, y - 0.22), (2.55, y - 0.22), (2.55, y + 0.22), (1.05, y + 0.22)], color=WRONG, width=1.0)
    words(c, (1.8, 6.25), "what the eye sees", "ink", "center", 0)
    x0, y0, w, h = 5.2, 1.15, 5.6, 4.3
    c.segment((2.55, y + 0.22), (x0, y0 + h), color=WRONG, width=0.8, dash="dashed")
    c.segment((2.55, y - 0.22), (x0, y0), color=WRONG, width=0.8, dash="dashed")

    def hill(p, q):
        return share[p] * math.exp(-(((q - place(SOUP[p][5])) / 0.42) ** 2) / 2)
    qs = np.linspace(30.5, 34.0, 150)

    def g(q, v):
        return (x0 + w * (q - 30.5) / 3.5, y0 + h * v / 0.95)
    c.polygon([g(30.5, 0), *[g(q, hill("D", q) + hill("T", q)) for q in qs], g(34.0, 0)], fill=tint(BLUE, 0.85), color=None, layer=BACK)
    c.path([g(q, hill("D", q) + hill("T", q)) for q in qs], color=BLUE, width=1.6)
    for p, colour in (("D", GREY), ("T", PROTEIN)):
        c.path([g(q, hill(p, q)) for q in qs], color=colour, width=1.6)
    c.segment((x0, y0), (x0 + w, y0), color="ink", width=1.0)
    for t in (31, 32, 33, 34):
        c.segment(g(t, 0), (g(t, 0)[0], y0 - 0.1), color="ink", width=0.8)
        c.text((g(t, 0)[0], y0 - 0.08), str(t), pos="below", gap=3)
    words(c, (x0 + w / 2, 0.25), "distance, mm", pos="center", gap=0)
    lines(c, (10.6, 4.7), ["the band"], BLUE, gap=0)
    lines(c, (10.6, 3.35), ["D, 31.2 kDa:", "72 \\% of the protein"], GREY, gap=0)
    lines(c, (10.6, 1.95), ["T, 30.0 kDa:", "27 \\%"], PROTEIN, gap=0)
    c.segment((10.5, 4.7), g(32.6, hill("D", 32.6) + hill("T", 32.6)), color=BLUE, width=0.6)
    c.segment((10.5, 3.35), g(32.42, hill("D", 32.42)), color=GREY, width=0.6)
    c.segment((10.5, 1.95), g(33.0, hill("T", 33.0)), color=PROTEIN, width=0.6)


def number(c, x, y, n):
    c.circle((x, y), 0.24, fill="white", color=WRONG, width=1.2)
    words(c, (x, y), str(n), WRONG, "center", 0)


@figure("b1-13-room-of-the-gel", size=(FULL, 3.3), kind="drawing",
        alt="A long bench in a laboratory, with six numbers. 1: the clear slab of gel, in gloves. 2: the tank with a closed lid, a lamp and two wires to a box. 3: a dye bath "
            "under a hood. 4: a jar with powder on a balance, under the same hood. 5: two containers for waste under the bench. 6: a wash basin beside the door. 7: the "
            "main switch on the wall.")
def room(c):
    page(c, FULL, 3.3)
    c.polygon([(0.1, 0.1), (W - 0.1, 0.1), (W - 0.1, 8.2), (0.1, 8.2)], fill="#F8FAFC", color="light", width=0.8, layer=BACK)
    c.polygon([(0.1, 3.0), (11.0, 3.0), (11.0, 3.3), (0.1, 3.3)], fill="#D6D3D1", color="ink", width=0.8)
    for x in (0.5, 5.6, 10.7):
        c.segment((x, 3.0), (x, 0.4), color="ink", width=1.4)
    c.segment((0.1, 0.4), (W - 0.1, 0.4), color="ink", width=1.0)
    # 1 the slab with two gloves
    c.polygon([(0.75, 3.75), (2.15, 3.75), (2.15, 5.45), (0.75, 5.45)], fill=GEL, color="#64748B", width=1.0)
    for i in range(5):
        c.polygon([(0.88 + 0.24 * i, 5.45), (1.06 + 0.24 * i, 5.45), (1.06 + 0.24 * i, 5.2), (0.88 + 0.24 * i, 5.2)], fill="#F8FAFC", color="#64748B", width=0.7)
    for s, x in ((-1, 0.75), (1, 2.15)):
        for j in range(3):
            c.rounded_rect(x - 0.28 if s < 0 else x - 0.14, 3.95 + 0.27 * j, x + 0.14 if s < 0 else x + 0.28, 4.2 + 0.27 * j, 0.1, fill="#A5B4FC", color="#4F46E5", width=0.7)
    c.segment((0.75, 3.3), (0.75, 3.75), color="ink", width=1.0)
    c.segment((2.15, 3.3), (2.15, 3.75), color="ink", width=1.0)
    number(c, 1.45, 5.95, 1)
    # 2 the tank
    c.polygon([(3.1, 3.3), (5.0, 3.3), (5.0, 5.0), (3.1, 5.0)], fill=WATER, color="ink", width=1.0)
    c.polygon([(3.55, 3.45), (4.55, 3.45), (4.55, 4.85), (3.55, 4.85)], fill=GEL, color="#64748B", width=0.8)
    for i in range(4):
        band(c, 3.7 + 0.23 * i, 3.95, 0.17, 0.5, 0.06)
    c.rounded_rect(3.0, 5.0, 5.1, 5.28, 0.08, fill="#CBD5E1", color="ink", width=1.0)
    bar(c, 5.75, 3.3, 1.35, 1.0, "ink", "#E2E8F0", 1.0)
    c.circle((6.05, 4.0), 0.11, fill=WRONG, color=None)
    c.path([(3.5, 5.28), (3.5, 5.6), (6.3, 5.6), (6.3, 4.3)], color="ink", width=1.1)
    c.path([(4.6, 5.28), (4.6, 5.45), (6.7, 5.45), (6.7, 4.3)], color=WRONG, width=1.1)
    number(c, 4.05, 6.1, 2)
    # 3 and 4 the hood
    c.path([(7.65, 3.3), (7.65, 6.9), (8.5, 7.5), (8.5, 8.2)], color="ink", width=1.2)
    c.path([(10.95, 3.3), (10.95, 6.9), (10.1, 7.5), (10.1, 8.2)], color="ink", width=1.2)
    c.segment((7.65, 6.6), (10.95, 6.6), color="muted", width=0.8)
    c.arrow((9.3, 6.85), (9.3, 7.9), color="mutedtext", width=0.9)
    c.polygon([(7.95, 3.35), (9.25, 3.35), (9.35, 3.8), (7.85, 3.8)], fill=BLUE, color="ink", width=0.9)
    number(c, 8.6, 4.4, 3)
    bar(c, 9.6, 3.3, 1.1, 0.3, "ink", "#E2E8F0", 0.9)
    c.polygon([(9.85, 3.65), (10.45, 3.65), (10.45, 4.35), (9.85, 4.35)], fill="white", color="ink", width=0.9)
    bar(c, 9.85, 3.65, 0.6, 0.35, None, "#E7E5E4")
    c.rounded_rect(9.8, 4.35, 10.5, 4.52, 0.05, fill="#94A3B8", color="ink", width=0.8)
    number(c, 10.15, 5.05, 4)
    # 5 the waste
    for x, fill in ((7.6, "#FDE68A"), (9.0, "#BFDBFE")):
        c.polygon([(x, 0.4), (x + 0.95, 0.4), (x + 0.95, 1.6), (x, 1.6)], fill=fill, color="ink", width=1.0)
        c.rounded_rect(x - 0.08, 1.6, x + 1.03, 1.8, 0.05, fill="#94A3B8", color="ink", width=0.8)
    number(c, 8.78, 2.35, 5)
    # 6 the basin, 7 the switch
    c.path([(11.55, 3.3), (11.65, 2.65), (12.85, 2.65), (12.95, 3.3)], color="ink", width=1.2)
    c.segment((11.4, 3.3), (13.1, 3.3), color="ink", width=1.2)
    c.segment((12.25, 2.65), (12.25, 0.4), color="ink", width=1.0)
    c.path([(12.6, 3.3), (12.6, 4.1), (12.2, 4.1), (12.2, 3.85)], color="ink", width=1.6)
    c.segment((12.2, 3.75), (12.2, 3.0), color="#7DB7E8", width=1.6)
    number(c, 12.25, 4.65, 6)
    c.rounded_rect(11.75, 5.7, 12.75, 6.8, 0.08, fill="#FDE68A", color="ink", width=1.0)
    c.circle((12.25, 6.25), 0.28, fill=WRONG, color="ink", width=0.8)
    number(c, 12.25, 7.35, 7)


_ = (blue, words)
