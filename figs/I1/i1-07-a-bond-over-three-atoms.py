"""I1, Chapter 7, Section 2: hills of two candidates, the two lengths, the model from two sides, three sums of three orbitals, their
levels, the cloud of one pair, a student with his tutor, the line that is no pair, and a bridge to number."""

import math

import numpy as np
from _i1_07 import (
    BB,
    BRIDGE,
    DIBORANE,
    DOWN,
    END,
    ETHANE_LINKS,
    LINKS,
    MARK,
    SMALL,
    STICK,
    UP,
    WRONG,
    box,
    bridge_wave,
    ce,
    cross,
    dot,
    ethane,
    letters,
    model,
    page,
    pair,
    rect,
    seen,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"
PLUS, MINUS = "#3B82C4", "#E08A3C"                       # the two signs of a wave


def hills(atoms, wide=7.0):
    """The sum of one hill for each pair of atoms, at their distance, as high as the product of the two charges over the distance."""
    z = [5, 5] + [1] * 6
    d = [(float(np.linalg.norm(atoms[i] - atoms[j])), z[i] * z[j]) for i in range(8) for j in range(i + 1, 8)]
    return lambda r: sum(q / s * math.exp(-((r - s) ** 2) / (2 * wide ** 2)) for s, q in d)


@figure("i1-07-electrons-as-a-ruler", size=(FULL, 3.1), kind="graph",
        alt="Two curves over the distance between two atoms, from 80 to 320 picometres. Upper curve, with bridges: the first hill is wide and flat "
            "on top, from 120 to 134 pm. Lower curve, built like ethane: the first hill is narrow and tall at 120 pm. Both have a hill near 178 pm for B to B "
            "and lower hills between 240 and 270 pm for B to a far H.")
def ruler(c):
    page(c, FULL, 3.1)
    one, two = hills(DIBORANE), hills(ethane(BB, END))
    top = max(two(r) for r in np.arange(110, 135, 0.5))
    peak = max(one(r) for r in np.arange(100, 150, 0.5))
    half = lambda f, m: sum(0.5 for r in np.arange(95, 160, 0.5) if f(r) > m / 2)
    assert peak < 0.8 * top and half(one, peak) > 1.7 * half(two, top)
    xt = range(100, 321, 50)
    a = ph.Frame(c, (80, 320), (0, 1.12), box=(1.0, 4.55, 13.1, 7.55))
    b = ph.Frame(c, (80, 320), (0, 1.12), box=(1.0, 1.15, 13.1, 4.15))
    for f, g, colour, words in ((a, one, MARK, "with two bridges"), (b, two, "#8A5A00", "built like ethane")):
        c.segment(f(80, 0), f(320, 0), width=1.0)
        for x in xt:
            c.segment(f(x, 0), f(x, 0) - (0, 0.1), width=0.8)
        xs = np.linspace(80, 320, 361)
        ys = [g(x) / top for x in xs]
        c.polygon([f(80, 0), *f.pts(xs, ys), f(320, 0)], fill=tint(colour, 0.8), color=None)
        c.path(f.pts(xs, ys), color=colour, width=1.9)
        c.text(f(318, 0.93), words, pos="left", gap=0, color=colour)
    for x in xt:
        c.label(b(x, 0) - (0, 0.12), str(x), pos="below", gap=1, size=SMALL)
    c.text((13.1, 0.2), "distance between two atoms (pm)", pos="left", gap=0, size=SMALL)
    c.label(b(178, two(177.5) / top) + (0, 0.08), r"\mathrm{B{-}B}", pos="above", gap=1, size=SMALL)
    c.label(a(178, one(177.5) / top) + (0, 0.08), r"\mathrm{B{-}B}", pos="above", gap=1, size=SMALL)
    c.text(a(134, 0.88), "ends and bridges", pos="above", gap=0, size=SMALL)
    c.text(b(131, 0.95), "six equal links", pos="right", gap=0, size=SMALL)
    for f, g in ((a, one), (b, two)):
        far = max(np.arange(235, 275, 1.0), key=g)
        c.label(f(far, g(far) / top) + (0, 0.1), r"\mathrm{B\cdots H}", pos="above", gap=0, size=SMALL)


@figure("i1-07-two-lengths", size=(0.95 * FULL, 2.9), kind="structure",
        alt="Diborane with the bridges in the plane of the page: two boron atoms side by side, one hydrogen above the middle and one below. A dimension "
            "line gives 177.5 pm from boron to boron. The links to the bridges are 133.9 pm long and those to the four ends 119.6 pm.")
def lengths(c):
    w = 0.95 * FULL
    page(c, w, 2.9)
    k, m = 0.0245, np.array((1.27 * w, 3.7))
    at = lambda p: m + k * np.array(p[:2])
    p = [at(q) for q in DIBORANE]
    # the ends lie before and behind the page: their distance to boron is drawn at its true length to the side
    ends = [p[0] + k * END * np.array((-math.cos(a), math.sin(a))) for a in (math.radians(28), math.radians(-28))]
    ends += [p[1] + k * END * np.array((math.cos(a), math.sin(a))) for a in (math.radians(28), math.radians(-28))]
    for b, two in ((p[0], ends[:2]), (p[1], ends[2:])):
        for e in two:
            c.segment(b, e, color=STICK, width=2.6)
        for h in (p[2], p[3]):
            c.segment(b, h, color=MARK, width=2.6)
    for h in (p[2], p[3], *ends):
        el.atom(c, h, "H", r=0.3, show="symbol", size=SMALL)
    for b in p[:2]:
        el.atom(c, b, "B", r=0.42, show="symbol")
    assert abs(np.linalg.norm(p[0] - p[2]) / k - BRIDGE) < 1e-6 and abs(np.linalg.norm(p[0] - p[1]) / k - BB) < 1e-6
    c.arrow(p[0] + (0.5, 0), p[1] - (0.5, 0), both=True, width=1.0)
    c.label((p[0] + p[1]) / 2, "177.5", pos="above", gap=3)
    c.label((p[1] + p[2]) / 2 + (0.12, 0.1), "133.9", pos="above right", gap=2, color=MARK)
    c.label((p[1] + ends[3]) / 2 + (-0.05, -0.12), "119.6", pos="below left", gap=1)
    c.text((m[0], 0.15), "all lengths in pm", pos="above", gap=0, size=SMALL)


@figure("i1-07-diborane-3d", size=(0.9 * FULL, 2.6), kind="molecule-3d",
        alt="Two views of one ball model of diborane. Left, from the front and a little from above: two boron atoms, two hydrogens at each end, one bridge "
            "above and one below. Right, along the line of the two boron atoms: the bridges stand straight up and down, the end hydrogens lie to the left "
            "and to the right, so the two planes cross at a right angle.")
def turned(c):
    w = 0.9 * FULL
    page(c, w, 2.6)
    balls = [(p, "B" if i < 2 else "H", 0.42 if i < 2 else 0.3) for i, p in enumerate(DIBORANE)]
    sticks = [(i, j, STICK if j > 3 else MARK, 3.4) for i, j in LINKS]
    model(c, (3.55, 3.75), 0.0145, balls, sticks, turn=24, tilt=16, show="symbol", size=SMALL)
    x = 9.3
    q = [seen(p, 90, 0) for p in DIBORANE]
    assert max(abs(v[0]) for v in q[:4]) < 1e-9 and max(abs(v[1]) for v in q[4:]) < 1e-9
    c.segment((x, 1.45), (x, 6.05), color=MARK, width=0.9, dash="dashed")
    c.segment((x - 2.35, 3.75), (x + 2.35, 3.75), color=STICK, width=0.9, dash="dashed")
    model(c, (x, 3.75), 0.0145, balls, sticks, turn=90, tilt=0, show="symbol", size=SMALL)
    c.text((x + 0.15, 5.85), "plane of the bridges", pos="right", gap=0, size=SMALL, color=MARK)
    c.text((x + 0.35, 2.95), "plane of the ends", pos="right", gap=0, size=SMALL)
    c.text((3.55, 0.6), "from the front", pos="center", gap=0)
    c.text((x, 0.6), "along the line B to B", pos="center", gap=0)


def patches(c, f, at, k, window, level, colour, n=110):
    """The part of the plane where f is over `level`, filled. Gives back how many closed parts there are."""
    parts = ph.contour(f, window, level, n)
    for line in parts:
        c.polygon([(at[0] + k * x, at[1] + k * y) for x, y in line], fill=tint(colour, 0.45), color=colour, width=0.9)
    return len(parts)


H2 = 1 / math.sqrt(2)
SUMS = ((0.5, H2, 0.5), (H2, 0.0, -H2), (0.5, -H2, 0.5))


@figure("i1-07-three-orbitals-one-cloud", size=(FULL, 2.5), kind="orbital",
        alt="Three panels, each with two boron atoms and the bridge hydrogen above their middle. First: one blue cloud over all three atoms, "
            "marked low. Second: a blue cloud on the left boron, an orange one on the right boron, nothing on hydrogen, and a broken line between "
            "them, marked as before. Third: an orange cloud round hydrogen between two blue ones, with a broken line on each side, marked high.")
def three(c):
    page(c, FULL, 2.5)
    w, k = 4.4, 0.0112
    window = (-190, 190, -130, 215)
    top = DIBORANE[2][1]
    for n, (sums, first, second) in enumerate(zip(SUMS, ("all three agree", "left against right", "the middle disagrees"),
                                                  ("level: low", "level: as before", "level: high"), strict=True)):
        x = 0.13 + n * w
        m = (x + w / 2, 2.95)
        f = bridge_wave(*sums)
        box(c, x + 0.03, 1.5, x + w - 0.03, 6.2, fill="white")
        patches(c, f, m, k, window, 0.075, PLUS)
        patches(c, lambda u, v, f=f: -f(u, v), m, k, window, 0.075, MINUS)
        if n == 1:
            c.segment((m[0], 1.75), (m[0], 5.5), color=WRONG, width=1.1, dash="dashed")
            assert abs(f(0, 60)) < 1e-12
        if n == 2:
            for line in ph.contour(f, window, 0.0, 110):
                near = [(u, v) for u, v in line if abs(u) < 75 and top - 75 < v < top + 85]
                for side in (-1, 1):
                    part = sorted(((v, u) for u, v in near if side * u > 14))
                    if len(part) > 6:
                        c.path([(m[0] + k * u, m[1] + k * v) for v, u in part], color=WRONG, width=1.1, dash="dashed")
        for p, s in ((DIBORANE[0], "B"), (DIBORANE[1], "B"), (DIBORANE[2], "H")):
            q = (m[0] + k * p[0], m[1] + k * p[1])
            c.circle(q, 0.17, fill="white", color="ink", width=0.6)
            c.label(q, ce(s), pos="center", gap=0, size="scriptsize")
        c.text((x + w / 2, 1.0), first, pos="center", gap=0, size=SMALL)
        c.text((x + w / 2, 0.4), second, pos="center", gap=0, size=SMALL, color=(DOWN, "ink", UP)[n])


@figure("i1-07-three-levels", size=(0.95 * FULL, 2.7), kind="energy-profile",
        alt="Two level drawings on one scale of energy. Left, two orbitals: one level at minus 1 with a pair of electrons, one at plus 1, empty. Right, "
            "three orbitals in a row: one level at minus 1.41 with a pair, one at 0 and one at plus 1.41, both empty.")
def levels(c):
    w = 0.95 * FULL
    page(c, w, 2.7)
    row = np.zeros((3, 3))
    row[0, 1] = row[1, 0] = row[1, 2] = row[2, 1] = -1
    three_of = np.linalg.eigvalsh(row)
    two_of = np.linalg.eigvalsh(row[:2, :2])
    assert np.allclose(two_of, (-1, 1)) and np.allclose(three_of, (-math.sqrt(2), 0, math.sqrt(2)))
    f = ph.Frame(c, (0, 1), (-1.75, 1.75), box=(1.4, 1.1, 2.54 * w - 0.1, 6.55))
    c.arrow(f(0, -1.75), f(0, 1.85), width=1.1)
    c.text(f(0, 1.75) + (0.15, 0.05), "energy", pos="right", gap=2, size=SMALL)
    for v, words in ((-math.sqrt(2), "-1.41"), (-1, "-1"), (0, "0"), (1, "+1"), (math.sqrt(2), "+1.41")):
        c.segment(f(0, v) - (0.1, 0), f(0, v), width=0.8)
        c.label(f(0, v) - (0.12, 0), words, pos="left", gap=2, size=SMALL)
    c.segment(f(0, 0), f(1, 0), color="muted", width=0.7, dash="dotted")
    for x, half, vals, words, atoms in ((0.27, 0.085, two_of, "two orbitals", ("B", "H")), (0.72, 0.085, three_of, "three in a row", ("B", "H", "B"))):
        n = len(atoms)
        for i in range(n):
            q = f(x + 0.0, 0) + ((i - (n - 1) / 2) * 0.62, 0)
            q = np.array((q[0], 0.72))
            if i:
                c.segment(q - (0.62, 0), q, color=STICK, width=1.6)
        for i, s in enumerate(atoms):
            letters(c, np.array((f(x, 0)[0] + (i - (n - 1) / 2) * 0.62, 0.72)), s, 0.21)
        for i, v in enumerate(vals):
            c.segment(f(x - half, v), f(x + half, v), color=DOWN if v < -0.5 else UP if v > 0.5 else "ink", width=2.6)
            if i == 0:
                for s in (-0.16, 0.16):
                    dot(c, f(x, v) + (s, 0), 0.11)
        c.text((f(x, 0)[0], 0.02), words, pos="above", gap=0, size=SMALL)
    c.text(f(0.72 + 0.1, -math.sqrt(2)), "the pair", pos="right", gap=2, size=SMALL, color=DOWN)
    c.text(f(0.72 + 0.1, 0) + (0, 0.24), "brings nothing", pos="right", gap=2, size=SMALL)


@figure("i1-07-one-cloud-three-atoms", size=(0.9 * FULL, 2.2), kind="orbital",
        alt="One cloud of an electron pair over boron, hydrogen and boron, drawn in five steps of blue. The darkest part lies round the hydrogen and runs "
            "without a break along both links to the two boron atoms, like an arch.")
def cloud(c):
    w = 0.9 * FULL
    page(c, w, 2.2)
    k = 0.0215
    m = (1.27 * w, 1.55)
    f = bridge_wave(*SUMS[0])
    g = lambda x, y: f(x, y) ** 2 if f(x, y) > 0 else 0.0
    window = (-215, 215, -75, 210)
    high = g(0, DIBORANE[2][1])
    steps = (0.03, 0.12, 0.24, 0.38, 0.6)
    top = DIBORANE[2][1]
    ridge = min(g((1 - t) * -BB / 2, t * top) for t in np.linspace(0.35, 1, 40))
    assert ridge > steps[1] * high, ridge / high
    shade = [tint(PLUS, t) for t in (0.84, 0.66, 0.46, 0.26, 0.02)]
    for i, s in enumerate(steps):
        for line in ph.contour(g, window, s * high, 130):
            pts = np.array(line)
            area = 0.5 * abs(np.dot(pts[:, 0], np.roll(pts[:, 1], 1)) - np.dot(pts[:, 1], np.roll(pts[:, 0], 1)))
            if area < 25:
                continue
            q, r = pts[len(pts) // 3], pts.mean(axis=0)
            inside = q + 0.06 * (r - q)
            fill = shade[i] if g(*inside) > s * high else (shade[i - 1] if i else "white")
            c.polygon([(m[0] + k * x, m[1] + k * y) for x, y in pts], fill=fill, color=None)
    for p, s in ((DIBORANE[0], "B"), (DIBORANE[1], "B"), (DIBORANE[2], "H")):
        q = (m[0] + k * p[0], m[1] + k * p[1])
        c.circle(q, 0.24, fill="white", color="ink", width=0.8)
        c.label(q, ce(s), pos="center", gap=0, size=SMALL)


@figure("i1-07-student-longuet-higgins", size=(FULL, 2.6), kind="story",
        alt="Two stick persons in a study. On the right an older man sits at a desk in front of a shelf with books. On the left a young man holds out a "
            "sheet of paper. A large copy of the sheet floats between them: two letters B, two letters H, and an arch of cloud over each side.")
def student(c):
    page(c, FULL, 2.6)
    c.segment((0.1, 0.55), (13.35, 0.55), width=1.2)
    # the shelf
    rect(c, 9.75, 2.95, 13.2, 6.3, fill="#EFE3CF", width=1.0)
    rng = np.random.default_rng(5)
    for y in (3.05, 4.7):
        rect(c, 9.85, y, 13.1, y + 1.45, fill="white", width=0.6)
        x = 9.95
        while x < 12.85:
            b = rng.uniform(0.15, 0.28)
            h = rng.uniform(0.95, 1.3)
            rect(c, x, y, x + b, y + h, fill=str(rng.choice(["#C9B79C", "#9DB4C0", "#B5838D", "#A3B18A", "#D9D9D9"])), width=0.4)
            x += b + 0.02
    # the desk and the tutor
    ph.person(c, (11.6, 0.55), 2.95, arm=-150, lean=-0.1)
    rect(c, 8.6, 1.75, 12.75, 1.95, fill="#C9A77A", width=0.9)
    rect(c, 8.8, 0.55, 9.05, 1.75, fill="#C9A77A", width=0.8)
    rect(c, 9.05, 0.55, 12.6, 1.75, fill="#E2CBA6", width=0.8)
    c.polygon([(9.2, 1.95), (10.0, 1.95), (10.15, 2.05), (9.35, 2.05)], fill="white", width=0.6)
    # the student
    hand = ph.person(c, (1.5, 0.55), 3.1, arm=5)
    c.polygon([hand + (-0.05, -0.1), hand + (0.6, 0.0), hand + (0.55, 0.65), hand + (-0.1, 0.55)], fill="white", width=0.8)
    for d in (0.15, 0.28, 0.41):
        c.segment(hand + (0.05, d - 0.05), hand + (0.45, d + 0.02), color="muted", width=0.6)
    # his sheet, large
    a = hand + (0.7, 0.5)
    c.segment(a, (4.1, 3.6), color="muted", width=0.7, dash="dotted")
    c.segment(hand + (0.65, 0.0), (4.1, 2.4), color="muted", width=0.7, dash="dotted")
    rect(c, 4.1, 2.35, 8.3, 6.2, fill="#FFFEF8", width=1.0)
    m = np.array((6.2, 4.3))
    for s in (-1, 1):
        arch = [m + (1.15 * math.cos(t), s * 0.98 * math.sin(t)) for t in np.linspace(0.12, math.pi - 0.12, 40)]
        c.path(arch, color=tint(PLUS, 0.55), width=15)
    for p, s in (((-1.15, 0), "B"), ((1.15, 0), "B"), ((0, 0.98), "H"), ((0, -0.98), "H")):
        c.label(m + p, ce(s), pos="center", gap=0)
    c.text((1.5, 5.6), "the student", pos="center", gap=0, size=SMALL)
    c.text((10.9, 1.15), "the tutor", pos="center", gap=0, size=SMALL)


def eight(c, m, k):
    q = [(-1.0, 0), (1.0, 0), (0, 1.0), (0, -1.0), (-1.95, 0.95), (-1.95, -0.95), (1.95, 0.95), (1.95, -0.95)]
    return [np.array(m) + k * np.array(p) for p in q]


@figure("i1-07-misconception-line-is-pair", size=(FULL, 2.7), kind="structure",
        alt="Left, crossed out in red: diborane with a pair of dots on each of its eight lines, 16 electrons. Right: the four end lines have a pair "
            "each, and over each bridge lies one bent cloud with one pair in it, 12 electrons.")
def lines(c):
    page(c, FULL, 2.7)
    k = 1.38
    left, right = eight(c, (3.2, 4.0), k), eight(c, (10.2, 4.0), k)
    used = 0
    for i, j in LINKS:
        c.segment(left[i], left[j], width=1.4)
        pair(c, left[i], left[j], 0.5, 0.25, 0.08)
        used += 2
    assert used == 16
    for i, p in enumerate(left):
        letters(c, p, "B" if i < 2 else "H", 0.26)
    cross(c, 0.6, 2.2, 5.8, 5.8)
    good = 0
    for s in (2, 3):
        a, h, b = right[0], right[s], right[1]
        way = [(1 - t) ** 2 * a + 2 * t * (1 - t) * (h + 0.55 * (h - (a + b) / 2)) + t ** 2 * b for t in np.linspace(0, 1, 40)]
        c.path(way, color=tint(PLUS, 0.6), width=17)
    for i, j in LINKS[:4]:
        c.segment(right[i], right[j], width=1.4)
        pair(c, right[i], right[j], 0.5, 0.25, 0.08)
        good += 2
    for s, sign in ((2, 1), (3, -1)):
        for d in (-0.13, 0.13):
            dot(c, right[s] + (d, -sign * 0.42), 0.085)
            good += 1
    assert good == 12
    for i, p in enumerate(right):
        if i in (2, 3):
            c.label(p, ce("H"), pos="center", gap=0, size=SMALL)
        else:
            letters(c, p, "B" if i < 2 else "H", 0.26)
    c.text((3.2, 1.3), "a pair on each line", pos="center", gap=0)
    c.text((3.2, 0.6), "16 electrons, but 12 are there", pos="center", gap=0, size=SMALL, color=WRONG)
    c.text((10.2, 1.3), "one pair for each bridge", pos="center", gap=0)
    c.label((10.2, 0.6), r"4\cdot 2+2\cdot 2=12", pos="center", gap=0, size=SMALL, color=MARK)


@figure("i1-07-check-bridge-or-end", size=(0.75 * FULL, 2.2), kind="molecule-3d",
        alt="A ball model of diborane. Hydrogen 1 is at the left end, 2 above the middle, 3 below the middle, and 4 at the right end. The other two "
            "end hydrogens have no number.")
def numbered(c):
    w = 0.75 * FULL
    page(c, w, 2.2)
    m, k = (1.27 * w, 2.8), 0.0165
    balls = [(p, "B" if i < 2 else "H", 0.42 if i < 2 else 0.32) for i, p in enumerate(DIBORANE)]
    q = model(c, m, k, balls, [(i, j, STICK, 3.4) for i, j in LINKS], turn=22, tilt=20, show="none")
    for i in (0, 1):
        c.label(np.array(m) + k * q[i][:2], ce("B"), pos="center", gap=0)
    for i, words in ((5, "1"), (2, "2"), (3, "3"), (6, "4")):
        c.label(np.array(m) + k * q[i][:2], words, pos="center", gap=0)


assert BRIDGE > END and ETHANE_LINKS
