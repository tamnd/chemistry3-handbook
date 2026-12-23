"""I1, Chapter 7, Section 3: a taker meets a giver, three states of aluminium chloride, why boron trifluoride stays single, boric acid,
boron in a glass, and six species to sort. The places and energies of single molecules are the computed ones of the data set group-13."""

import math

import numpy as np
from _i1_07 import (
    DATA,
    DOWN,
    LINKS,
    MARK,
    NUMBER,
    SMALL,
    STICK,
    box,
    ce,
    dimer,
    dot,
    letters,
    lone,
    model,
    page,
    rect,
    seen,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"
LOBE = "#C9DDF2"
R3 = math.sqrt(3)


def upright(atoms):
    """A computed molecule with its places in pm, turned so that z of the data points up on the page."""
    return [(s, np.array((x, z, -y))) for s, (x, y, z) in atoms]


def drop(c, p, up, long=1.0, wide=0.36, fill=LOBE, dash="dashed"):
    """One lobe of an orbital: a drop that starts at p and points in the direction `up`."""
    u = np.array(up, float) / np.linalg.norm(up)
    n = np.array([-u[1], u[0]])
    t = np.linspace(0, 2 * math.pi, 60)
    pts = [np.array(p) + long * (1 - math.cos(a)) / 2 * u + wide * math.sin(a) * math.sin(a / 2) ** 1.5 * n for a in t]
    c.polygon(pts, fill=fill, color="muted", width=0.8)


@figure("i1-07-empty-place", size=(FULL, 2.9), kind="molecule-3d",
        alt="Left, before: ammonia hangs over a flat molecule of boron trifluoride. The lone pair of nitrogen, two dots, points down to a pale empty "
            "lobe over boron. Right, after: nitrogen and boron are joined by a green stick, and the three fluorine atoms are bent down like the "
            "ribs of an umbrella. Beside the new bond stands its length, 167 pm, and under the drawings: flat, and folded back by 15 degrees.")
def umbrella(c):
    page(c, FULL, 2.9)
    k = 0.0118
    bn = next(d for giver, state, d, _ in DATA.meetings() if (giver, state) == ("H3N", "gas"))
    flat, amm, both = upright(DATA.places("BF3")), upright(DATA.places("NH3")), upright(DATA.together(bn))
    size = {"B": 0.4, "F": 0.36, "N": 0.38, "H": 0.25}
    turn, tilt = 14, 13

    def draw(x, y, atoms, extra=()):
        balls = [(p, s, size[s]) for s, p in atoms]
        near = [(i, j) for i in range(len(balls)) for j in range(i + 1, len(balls))
                if {balls[i][1], balls[j][1]} in ({"B", "F"}, {"N", "H"}) and np.linalg.norm(balls[i][0] - balls[j][0]) < 160]
        return model(c, (x, y), k, balls, near + list(extra), turn=turn, tilt=tilt, show="symbol")

    x = 3.4
    drop(c, (x, 2.55), (0, 1), 1.35)
    drop(c, (x, 2.55), (0, -1), 1.2)
    draw(x, 2.55, flat)
    top = 5.75
    drop(c, (x, top), (0, -1), 1.3, 0.34, tint("#0353C9", 0.75))
    draw(x, top, amm)
    for s in (-0.12, 0.12):
        dot(c, (x + s, top - 0.92), 0.075)
    c.text((x + 0.62, 3.75), "an empty place", pos="right", gap=0, size=SMALL)
    c.text((x + 0.62, 4.75), "a lone pair", pos="right", gap=0, size=SMALL)
    c.arrow((6.75, 3.7), (7.95, 3.7), width=1.8)
    x = 10.3
    i, j = (next(n for n, (s, _) in enumerate(both) if s == q) for q in "BN")
    draw(x, 2.95, both, [(i, j, MARK, 4.2)])
    q = [k * seen(both[n][1], turn, tilt) for n in (i, j)]
    m = np.array((x, 2.95)) + (q[0] + q[1])[:2] / 2
    c.segment(m + (0.12, 0), m + (0.75, 0), color="muted", width=0.7)
    c.text(m + (0.8, 0), f"the new bond, {bn:.0f} pm", pos="right", gap=0, size=SMALL, color=MARK)
    c.text((3.4, 0.35), "flat", pos="center", gap=0)
    c.text((10.3, 0.35), f"folded back by {DATA.fold(bn):.0f}°", pos="center", gap=0)


def layer():
    """A sheet of aluminium chloride, ideal: two layers of chlorine, one unit apart in each, and aluminium in two of three holes.
    Gives (aluminium, upper chlorine, lower chlorine) as places in the plane."""
    a, b = np.array((1.0, 0.0)), np.array((0.5, R3 / 2))
    al, up, low = [], [], []
    for i in range(-9, 10):
        for j in range(-9, 10):
            p = i * a + j * b
            up.append(p + (a + b) / 3)
            low.append(p + 2 * (a + b) / 3)
            if (i - j) % 3:
                al.append(p)
    return al, up, low


@figure("i1-07-aluminium-chloride-three-faces", size=(FULL, 2.7), kind="particles",
        alt="Three drawings from left to right. The solid: a sheet of aluminium atoms in rings of six, seen from above, each with three green chlorine "
            "atoms over it and three under it. The gas near 150 degrees: a molecule of two aluminium atoms with two chlorine bridges and four ends. The "
            "hot thin gas: two single flat molecules with three chlorine atoms each.")
def faces(c):
    page(c, FULL, 2.7)
    al, up, low = layer()
    x0, y0, x1, y1 = 0.15, 1.55, 4.75, 6.6
    s, mid = 1.02, np.array((2.45, 4.08))
    inside = lambda p, d=0.0: x0 + d < p[0] < x1 - d and y0 + d < p[1] < y1 - d
    spots = [mid + s * p for p in al]
    spots = [p for p in spots if inside(p, 0.6)]
    used = {"up": set(), "low": set()}
    for q, name in ((low, "low"), (up, "up")):
        places = [mid + s * p for p in q]
        for p in spots:
            touch = [i for i, v in enumerate(places) if np.linalg.norm(v - p) < 0.6 * s]
            assert len(touch) == 3
            used[name].update(touch)
        if name == "low":
            for i in used[name]:
                c.circle(places[i], 0.27, fill=tint(el.colour("Cl"), 0.62), color="muted", width=0.5)
            for p in spots:
                for i in (i for i, v in enumerate(places) if np.linalg.norm(v - p) < 0.6 * s):
                    c.segment(p, p + 0.62 * (places[i] - p), color="muted", width=1.0)
        else:
            for p in spots:
                el.atom(c, p, "Al", r=0.2, show="none")
                for i in (i for i, v in enumerate(places) if np.linalg.norm(v - p) < 0.6 * s):
                    c.segment(p, places[i], color=STICK, width=1.6)
            for i in used[name]:
                el.atom(c, places[i], "Cl", r=0.24, show="none")
    k = 0.0079
    size = {"Al": 0.31, "Cl": 0.28}
    pair = [(p, s, size[s]) for s, p in zip(["Al"] * 2 + ["Cl"] * 6, dimer(206.1, 225.0, 320, 123), strict=True)]
    model(c, (7.35, 4.1), k, pair, [(i, j, STICK if j > 3 else MARK, 2.6) for i, j in LINKS], turn=17, tilt=26, show="symbol")
    third = [206 * np.array((math.cos(a), 0, math.sin(a))) for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
    one = [((0, 0, 0), "Al", size["Al"])] + [(p, "Cl", size["Cl"]) for p in third]
    for at, turn, tilt in (((11.55, 5.2), 10, 60), ((11.8, 2.65), 40, 35)):
        model(c, at, k, one, [(0, 1), (0, 2), (0, 3)], turn=turn, tilt=tilt, show="symbol", stick=2.6)
    for x, first, second in ((2.45, "solid", "six neighbours"), (7.35, "gas, 150 °C", "pairs, two bridges"), (11.8, "hot, thin gas", "single molecules")):
        c.text((x, 0.95), first, pos="center", gap=0)
        c.text((x, 0.35), second, pos="center", gap=0, size=SMALL)


@figure("i1-07-why-bf3-stays-single", size=(FULL, 2.7), kind="graph",
        alt="Two bar graphs. Left, by how many percent a link gets longer with a fourth neighbour: boron to fluorine 7.4, boron to hydrogen 3.7. "
            "Right, the heat when two flat molecules join, all below zero: aluminium fluoride 218, borane 165, aluminium chloride 124. For boron "
            "trifluoride there is no bar, and the words no pairs stand there.")
def single(c):
    page(c, FULL, 2.7)
    names = (("BF3", "BF4-", "F", "B{-}F"), ("BH3", "BH4-", "H", "B{-}H"))
    grown = [100 * (DATA.link(b, "B", y) / DATA.link(a, "B", y) - 1) for a, b, y, _ in names]
    assert round(grown[0]) == 7 and round(grown[1]) == 4
    f = ph.Frame(c, (0, 2), (0, 8), box=(1.0, 1.2, 4.6, 5.7))
    for v in range(0, 9, 2):
        c.segment(f(0, v), f(2, v), color="light", width=0.5)
        c.label(f(0, v), str(v), pos="left", gap=3, size=SMALL)
    for i, (v, n) in enumerate(zip(grown, names, strict=True)):
        a, b = f(i + 0.22, 0), f(i + 0.78, v)
        rect(c, a[0], a[1], b[0], b[1], fill=tint(MARK, 0.35 if i == 0 else 0.7), width=0.8)
        c.label(f(i + 0.5, 0), rf"\mathrm{{{n[3]}}}", pos="below", gap=4)
        c.label(f(i + 0.5, v), f"{v:.1f}", pos="above", gap=2, size=SMALL)
    c.segment(f(0, 0), f(2, 0), width=1.0)
    c.text((0.2, 6.4), "link longer by (percent)", pos="right", gap=0, size=SMALL)
    heats = (("BF3", None), ("AlF3", "2 AlF3 join"), ("BH3", "2 BH3 join"), ("AlCl3", "2 AlCl3 join"))
    g = ph.Frame(c, (0, 4), (-250, 0), box=(7.3, 0.5, 13.2, 5.0))
    for v in range(-250, 1, 50):
        c.segment(g(0, v), g(4, v), color="light" if v else "ink", width=0.5 if v else 1.0)
        c.label(g(0, v), str(v) if v else "0", pos="left", gap=3, size=SMALL)
    for i, (single_one, name) in enumerate(heats):
        c.label(g(i + 0.5, 0), ce("2" + single_one), pos="above", gap=4)
        if name:
            v = NUMBER[name]
            p, q = g(i + 0.22, v), g(i + 0.78, 0)
            rect(c, p[0], p[1], q[0], q[1], fill=tint(DOWN, 0.6), width=0.8)
            c.label(g(i + 0.5, v), f"{v:.0f}", pos="below", gap=3, size=SMALL)
        else:
            c.text(g(i + 0.5, -25), "no pairs", pos="center", gap=0, size=SMALL)
    c.text((6.4, 6.4), "heat of joining (kJ/mol)", pos="right", gap=0, size=SMALL)


def group(c, at, middle, arms, long=1.0, marked=None, bend=1):
    """A middle atom with OH groups in the directions `arms`. The arm number `marked` has its oxygen in a ring."""
    at = np.array(at, float)
    for n, a in enumerate(arms):
        u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        v = np.array((math.cos(math.radians(a + 55 * bend)), math.sin(math.radians(a + 55 * bend))))
        o, h = at + long * u, at + long * u + 0.62 * v
        c.segment(at, o, color=MARK if n == marked else STICK, width=2.6)
        c.segment(o, h, color=STICK, width=2.0)
        el.atom(c, h, "H", r=0.2, show="symbol", size=SMALL)
        el.atom(c, o, "O", r=0.29, show="symbol", size=SMALL)
        if n == marked:
            c.circle(o, 0.4, color=MARK, width=1.8)
    el.atom(c, at, middle, r=0.34, show="symbol", size=SMALL)


@figure("i1-07-boric-acid-takes-oh", size=(FULL, 2.1), kind="mechanism",
        alt="Boric acid, a boron atom with three OH groups, and a water molecule whose oxygen has a green ring, react to a boron atom with four OH groups "
            "and a minus sign, and a proton. The ringed oxygen is now the fourth arm of boron. All three hydrogens of boric acid are still there.")
def boric(c):
    page(c, FULL, 2.1)
    y = 3.05
    group(c, (2.0, y), "B", (90, 210, 330))
    c.label((3.85, y), "+", pos="center", gap=0)
    o = np.array((4.95, y))
    for a in (-50, -130):
        h = o + 0.66 * np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        c.segment(o, h, color=STICK, width=2.0)
        el.atom(c, h, "H", r=0.2, show="symbol", size=SMALL)
    el.atom(c, o, "O", r=0.29, show="symbol", size=SMALL)
    c.circle(o, 0.4, color=MARK, width=1.8)
    for d in (0.09, -0.09):
        c.arrow((6.15, y + d) if d > 0 else (7.25, y + d), (7.25, y + d) if d > 0 else (6.15, y + d), width=1.0)
    group(c, (9.25, y), "B", (0, 90, 180, 270), marked=2)
    c.label((10.85, y + 1.05), r"{-}", pos="center", gap=0, size="large")
    c.label((11.55, y), "+", pos="center", gap=0)
    el.atom(c, (12.5, y), "H", r=0.24, show="symbol", size=SMALL)
    c.label((12.86, y + 0.3), "+", pos="center", gap=0, size=SMALL)
    for x, words in ((2.0, "boric acid"), (4.95, "water"), (9.25, "four equal arms"), (12.5, "the acid")):
        c.text((x, 0.45), words, pos="center", gap=0, size=SMALL)


@figure("i1-07-boron-in-glass", size=(0.95 * FULL, 2.8), kind="particles",
        alt="A flat net of atoms joined by red oxygen atoms. Most knots are silicon with four oxygen atoms. Two neighbouring knots are boron with three "
            "oxygen atoms and no link between them. One knot is boron with four oxygen atoms and a minus sign, and beside it lies a sodium ion.")
def glass(c):
    w = 0.95 * FULL
    page(c, w, 2.8)
    nx, ny, s = 5, 3, 1.72
    x0, y0 = 1.35, 1.75
    rng = np.random.default_rng(4)
    at = {(i, j): np.array((x0 + s * i, y0 + s * j)) + rng.uniform(-0.13, 0.13, 2) for i in range(nx) for j in range(ny)}
    kind = dict.fromkeys(at, "Si")
    three = ((1, 1), (2, 1))
    four = (3, 1)
    for p in (*three, four):
        kind[p] = "B"
    count = dict.fromkeys(at, 0)
    ends = []
    for (i, j), p in at.items():
        for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            q = (i + di, j + dj)
            if {(i, j), q} == set(three):
                continue
            if q in at:
                count[i, j] += 1
                if di + dj > 0:
                    m = (p + at[q]) / 2 + rng.uniform(-0.12, 0.12, 2)
                    for e in (p, at[q]):
                        c.segment(e, m, color=STICK, width=1.7)
                    ends.append(m)
            else:
                m = p + 0.5 * s * np.array((di, dj))
                c.segment(p, m, color=STICK, width=1.7)
                c.segment(m, m + 0.22 * np.array((di, dj)), color=STICK, width=1.7, dash="dotted")
                ends.append(m)
                count[i, j] += 1
    assert all(count[p] == (3 if p in three else 4) for p in at)
    for m in ends:
        el.atom(c, m, "O", r=0.17, show="none")
    for p, q in at.items():
        el.atom(c, q, kind[p], r=0.31, show="symbol", size=SMALL)
        if kind[p] == "B":
            c.circle(q, 0.4, color=MARK, width=1.6, dash="dashed" if p in three else "solid")
    p = at[four]
    c.label(p + (0.46, 0.4), r"{-}", pos="center", gap=0)
    na = p + (0.86, -0.86)
    el.atom(c, na, "Na", r=0.36, show="symbol", charge=1, size=SMALL)
    x = 9.75
    el.atom(c, (x, 5.6), "O", r=0.17, show="none")
    c.text((x + 0.4, 5.6), "oxygen", pos="right", gap=0, size=SMALL)
    for y, words, dash in ((4.4, "boron, 3 O", "dashed"), (3.2, "boron, 4 O,", "solid")):
        c.circle((x, y), 0.3, color=MARK, width=1.6, dash=dash)
        c.text((x + 0.5, y), words, pos="right", gap=0, size=SMALL)
    c.text((x + 0.5, 2.65), "with sodium ion", pos="right", gap=0, size=SMALL)


@figure("i1-07-check-taker-or-giver", size=(FULL, 2.8), kind="structure",
        alt="Six species drawn with letters, lines for bonds, and two dots for each lone pair. BCl3 and AlCl3: three lines, three lone pairs on each "
            "chlorine, none on the middle atom. NH3: three lines and one pair on nitrogen. H2O: two pairs on oxygen. CH4: four lines and no pair. F minus: "
            "four pairs.")
def takers(c):
    page(c, FULL, 2.8)
    w = 13.46 / 3
    chlor = [(a, [a + 90, a, a - 90]) for a in (90, 210, 330)]
    species = [("BCl3", "B", "Cl", chlor, []), ("NH3", "N", "H", [(210, []), (270, []), (330, [])], [90]), ("AlCl3", "Al", "Cl", chlor, []),
               ("H2O", "O", "H", [(218, []), (322, [])], [55, 125]), ("CH4", "C", "H", [(a, []) for a in (0, 90, 180, 270)], []),
               ("F^-", "F", "", [], [0, 90, 180, 270])]
    outer = {"B": 3, "N": 5, "Al": 3, "O": 6, "C": 4, "F": 7, "Cl": 7, "H": 1, "": 0}
    for n, (name, middle, end, arms, own) in enumerate(species):
        m = np.array((w * (n % 3 + 0.5), 5.45 - 3.4 * (n // 3)))
        box(c, w * (n % 3) + 0.08, m[1] - 1.85, w * (n % 3 + 1) - 0.08, m[1] + 1.55, fill="white")
        dots = 2 * len(arms) + 2 * len(own)
        for a, pairs in arms:
            u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
            e = m + 0.88 * u
            c.segment(m, e, width=1.4)
            letters(c, e, end, 0.24)
            for b in pairs:
                lone(c, e, b, 0.32)
                dots += 2
        letters(c, m, middle, 0.25)
        for b in own:
            lone(c, m, b, 0.32)
        assert dots == outer[middle] + len(arms) * outer[end] + (name == "F^-"), name
        c.label((m[0] - w / 2 + 0.25, m[1] - 1.5), ce(name), pos="right", gap=0)


assert box
