"""I1, Chapter 7, Section 4: one solid in three glasses, the valley of aluminium, the map of the oxides with two faces, the rule
that fails twice, a soil at two values of pH, and three unknown oxides."""

import math

import numpy as np
from _i1_07 import DATA, GOOD, MARK, SMALL, WRONG, box, ce, page, rect, say
from chb.figlib import FULL, figure, ptable, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"
WATER, SOLID = "#DCECF6", "#F4F4F2"


def heap(c, x, y, half, high, seed=1, n=170, size=0.09):
    """A heap of white grains with its foot at height y."""
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < n:
        u, v = rng.uniform(-1, 1), rng.uniform(0, 1)
        if v < 1 - u * u:
            pts.append((x + half * u, y + high * v))
    for px, py in sorted(pts, key=lambda p: -p[1]):
        c.circle((px, py + size), size, fill=SOLID, color="muted", width=0.5)


def glass(c, x, y, half, high, level, solid=False, seed=1):
    """A beaker with a liquid, and white grains on its floor when `solid`."""
    c.polygon([(x - half, y), (x + half, y), (x + half, y + level), (x - half, y + level)], fill=WATER, color=None)
    c.segment((x - half, y + level), (x + half, y + level), color="muted", width=0.8)
    if solid:
        heap(c, x, y + 0.03, 0.78 * half, 0.3 * high, seed)
    c.path([(x - half - 0.1, y + high), (x - half, y + high - 0.12), (x - half, y), (x + half, y), (x + half, y + high - 0.12), (x + half + 0.1, y + high)],
           color="ink", width=1.4)


@figure("i1-07-oxide-with-two-faces", size=(0.9 * FULL, 2.2), kind="drawing",
        alt="Three beakers in a row. In the left one, an acid, the liquid is clear and nothing lies at the bottom. In the middle one, plain water, a "
            "heap of white grains lies at the bottom. In the right one, a strong base, the liquid is clear again.")
def glasses(c):
    w = 0.9 * FULL
    page(c, w, 2.2)
    for n, (words, ion, solid) in enumerate((("an acid", "Al^3+", False), ("plain water", "Al(OH)3", True), ("a strong base", "Al(OH)4^-", False))):
        x = 2.54 * w * (n + 0.5) / 3
        glass(c, x, 1.75, 1.25, 3.35, 2.5, solid)
        c.text((x, 1.15), words, pos="center", gap=0)
        c.label((x, 0.45), ce(ion), pos="center", gap=0, size=SMALL)


@figure("i1-07-solubility-valley", size=(FULL, 3.2), kind="graph",
        alt="A graph of dissolved aluminium against pH from 3 to 12, with powers of ten on the upright axis. A thick full line falls steeply from the left, "
            "has a round floor of about one hundredth of a millionth mole per litre near pH 6.3, and rises less steeply to the right. Two broken straight "
            "lines cross near pH 6 a little lower. The left one lies above the full line by a factor of 16, the right one close to it.")
def valley(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (3, 12), (-10, 0), box=(1.55, 1.25, 13.1, 7.75))
    for v in range(-10, 1, 2):
        c.segment(f(3, v), f(12, v), color="light", width=0.5)
        c.label(f(3, v), rf"10^{{{v}}}" if v else "1", pos="left", gap=4, size=SMALL)
    for x in range(3, 13):
        c.segment(f(x, -10), f(x, -10) - (0, 0.1), width=0.8)
        c.label(f(x, -10), str(x), pos="below", gap=5, size=SMALL)
    c.segment(f(3, -10), f(12, -10), width=1.0)
    c.segment(f(3, -10), f(3, 0), width=1.0)
    xs = np.linspace(3, 12, 181)
    k1, k2 = DATA.walls()
    for k, slope, colour in ((k1, -3, "#B45309"), (k2, 1, "#1D4ED8")):
        pts = [f(x, k + slope * x) for x in xs if -10 <= k + slope * x <= 0]
        c.path(pts, color=colour, width=1.5, dash="dashed")
    c.path([f(x, math.log10(sum(DATA.species(x).values()))) for x in xs if sum(DATA.species(x).values()) < 1], color=MARK, width=2.6)
    ph0, least = DATA.floor(lambda x: sum(DATA.species(x).values()))
    say(ph0, 6.3, 1)
    say(least * 1e8, 1.2, 1)
    p = f(ph0, math.log10(least))
    c.circle(p, 0.1, fill=MARK, width=0.5)
    c.segment(p + (0, 0.12), p + (0, 1.35), color="muted", width=0.7)
    c.label(p + (0, 1.35), r"\mathrm{pH}\ 6.3", pos="above", gap=1, size=SMALL, color=MARK)
    c.label(f(3.75, k1 - 3 * 3.75) + (0.2, 0.1), ce("Al^3+"), pos="right", gap=2, color="#B45309")
    c.label(f(10.6, k2 + 10.6) + (0, 0.2), ce("Al(OH)4^-"), pos="above left", gap=2, color="#1D4ED8")
    c.text(f(8.9, math.log10(sum(DATA.species(8.9).values()))) + (0.2, -0.25), "all five species", pos="right", gap=0, size=SMALL, color=MARK)
    c.text((0.15, 8.0), "mol/L", pos="right", gap=0, size=SMALL)
    c.text((13.1, 0.3), "pH", pos="left", gap=0)


FIRST = ("Zn", "Sn", "Pb", "Al", "Be")
LONGER = ("Ga", "In", "Sc", "Ti", "V", "Zr", "Cr", "Fe", "Co", "Cu", "Ag", "Au", "Ge", "Sb", "Bi", "Te")


@figure("i1-07-amphoteric-map", size=(FULL, 2.1), kind="periodic-table",
        alt="The table of the elements without the two rows below. Dark cells: beryllium, aluminium, zinc, tin and lead. Light cells: scandium, titanium, "
            "vanadium, chromium, iron, cobalt, copper, gallium, germanium, zirconium, silver, indium, antimony, tellurium, gold and bismuth. A thick stepped line "
            "divides metals and non-metals.")
def table(c):
    skip = {s for s in el.SYMBOLS if 57 <= el.SYMBOLS.index(s) + 1 <= 71 or 89 <= el.SYMBOLS.index(s) + 1 <= 103}
    only = {s for s in el.SYMBOLS if s not in skip}
    at = ptable.ptable(c, colours={**dict.fromkeys(LONGER, "#BFE0DC"), **dict.fromkeys(FIRST, MARK)}, only=only)
    assert len(FIRST) + len(LONGER) == 21 and set(FIRST + LONGER) <= set(at)
    corner = lambda s: (at[s][0] - 0.5, at[s][1] + 0.5)
    pts = [corner("B")]
    for a in ("Si", "As", "Te", "At"):
        x, y = corner(a)
        pts += [(pts[-1][0], y), (x, y)]
    pts.append((pts[-1][0], pts[-1][1] - 1))
    c.path(pts, width=2.4)
    x, y = at["Sc"][0] + 0.2, at["Be"][1] + 0.55
    for i, (colour, words) in enumerate(((MARK, "in nearly every book"), ("#BFE0DC", "in the longer lists"))):
        c.polygon([(x, y - i), (x + 0.6, y - i), (x + 0.6, y - i + 0.5), (x, y - i + 0.5)], fill=colour, color="muted", width=0.6)
        c.text((x + 0.8, y - i + 0.25), words, pos="right", gap=0, size=SMALL)


@figure("i1-07-misconception-oxide-is-base", size=(FULL, 2.6), kind="drawing",
        alt="A table of five oxides. Columns: the oxide, what the rule says, dissolves in acid, dissolves in a strong base. Calcium oxide and magnesium "
            "oxide: rule base, yes, no. Aluminium oxide and zinc oxide: rule base, yes, yes, and the rule is crossed out in red. Silicon oxide: rule "
            "acid, no, yes.")
def rule(c):
    page(c, FULL, 2.6)
    x = (0.4, 3.2, 6.6, 9.9)
    for a, words in zip(x, ("oxide", "the rule says", "goes into acid", "goes into base"), strict=True):
        c.text((a, 6.1), words, pos="right", gap=0, size=SMALL, color="muted")
    c.segment((0.2, 5.65), (13.25, 5.65), width=1.0)
    rows = (("CaO", "base", True, False), ("MgO", "base", True, False), ("Al2O3", "base", True, True), ("ZnO", "base", True, True), ("SiO2", "acid", False, True))
    wrong = 0
    for i, (name, says, acid, base) in enumerate(rows):
        y = 5.1 - i
        truth = "both" if acid and base else "base" if acid else "acid"
        bad = truth != says
        wrong += bad
        if bad:
            rect(c, 0.2, y - 0.47, 13.25, y + 0.47, fill="#FBE9ED", color=None)
        c.label((x[0], y), ce(name), pos="right", gap=0)
        c.text((x[1], y), "a base" if says == "base" else "an acid", pos="right", gap=0, color=WRONG if bad else "ink")
        if bad:
            c.segment((x[1] - 0.05, y), (x[1] + 1.25, y), color=WRONG, width=1.4)
            c.text((x[1] + 1.45, y), "both", pos="right", gap=0, color=GOOD)
        for a, yes in ((x[2], acid), (x[3], base)):
            c.text((a, y), "yes" if yes else "no", pos="right", gap=0, color=GOOD if yes else "muted")
    assert wrong == 2


@figure("i1-07-acid-rain-and-roots", size=(FULL, 2.8), kind="particles",
        alt="Two cuts through a soil with a small tree. Left, pH 6: between the grey grains stands clear water with a single dot. Right, pH 4, with "
            "rain from a dark cloud: the same water is full of dots, and they are at the roots.")
def soil(c):
    page(c, FULL, 2.8)
    for side, (x0, acid) in enumerate(((0.1, False), (6.88, True))):
        x1 = x0 + 6.48
        rng = np.random.default_rng(8)
        ground, low = 4.25, 0.95
        rect(c, x0, low, x1, ground, fill=WATER, color=None)
        grains = []
        for _ in range(1500):
            r = rng.uniform(0.28, 0.47)
            p = np.array((rng.uniform(x0 + r, x1 - r), rng.uniform(low + r, ground - r)))
            if all(np.linalg.norm(p - q) > r + s + 0.07 for q, s in grains) and abs(p[0] - (x0 + 2.0)) > 0.25 + r:
                grains.append((p, r))
        for p, r in grains:
            a = np.sort(rng.uniform(0, 2 * math.pi, 9))
            c.polygon([p + r * rng.uniform(0.86, 1.0) * np.array((math.cos(t), math.sin(t))) for t in a], fill="#CDBFA8", color="#7A6A52", width=0.7)
        # the tree and its roots
        t = x0 + 2.0
        c.path([(t - 0.13, ground), (t - 0.08, ground + 1.0), (t + 0.08, ground + 1.0), (t + 0.13, ground)], color="#6B4F2A", width=1.0, closed=True, fill="#8B6B3E")
        for dy, half in ((0.75, 0.75), (1.25, 0.6), (1.75, 0.42)):
            c.polygon([(t - half, ground + dy), (t + half, ground + dy), (t, ground + dy + 0.85)], fill="#6E9B6B" if not acid else "#A9A565", width=0.8)
        roots = ([(t, ground), (t - 0.04, 3.2), (t + 0.05, 2.2), (t, 1.35)], [(t, 3.5), (t - 0.1, 3.3), (t - 0.16, 2.95)], [(t, 2.9), (t + 0.12, 2.7), (t + 0.18, 2.3)])
        for r in roots:
            c.path(r, color="#6B4F2A", width=2.0, smooth=True)
        # the dots between the grains
        n, dots = (60 if acid else 1), []
        while len(dots) < n:
            p = np.array((rng.uniform(x0 + 0.15, x1 - 0.15), rng.uniform(low + 0.1, ground - 0.12)))
            if all(np.linalg.norm(p - q) > r + 0.08 for q, r in grains) and all(np.linalg.norm(p - q) > 0.2 for q in dots) and abs(p[0] - t) > 0.13:
                dots.append(p)
        for p in dots:
            c.circle(p, 0.07, fill="#BE123C", color=None)
        c.segment((x0, ground), (x1, ground), color="#6B4F2A", width=1.8)
        if acid:
            for dx, r in ((0, 0.42), (0.55, 0.52), (1.1, 0.4), (0.55, 0.36)):
                c.circle((x0 + 4.2 + dx, 6.35), r, fill="#8A929C", color=None)
            for i in range(6):
                q = (x0 + 4.05 + 0.27 * i, 5.75 - 0.18 * (i % 2))
                c.segment(q, (q[0] - 0.14, q[1] - 0.6), color="#4B7BA8", width=1.1)
        c.label((x0 + 3.24, 0.42), rf"\mathrm{{pH}}\ {4 if acid else 6}", pos="center", gap=0)
    total = lambda x: sum(DATA.species(x).values())
    assert round(total(4) / total(6), -3) == 9000


@figure("i1-07-check-two-faces", size=(0.95 * FULL, 2.6), kind="drawing",
        alt="Six test tubes in three pairs, A, B and C. The left tube of each pair holds an acid, the right one a strong base. A: clear in acid, white "
            "solid in base. B: white solid in acid, clear in base. C: clear in both.")
def unknown(c):
    w = 0.95 * FULL
    page(c, w, 2.6)
    for n, (name, acid, base) in enumerate((("A", True, False), ("B", False, True), ("C", True, True))):
        m = 2.54 * w * (n + 0.5) / 3
        c.text((m, 6.15), name, pos="center", gap=0, size="large")
        for d, clear, words in ((-0.95, acid, "acid"), (0.95, base, "base")):
            x, r, y = m + d, 0.42, 1.55
            wall = [(x - r, 5.4), (x - r, y + r)] + [(x - r * math.cos(t), y + r - r * math.sin(t)) for t in np.linspace(0, math.pi, 25)] + [(x + r, 5.4)]
            c.polygon([(x - r, 4.6), *wall[1:-1], (x + r, 4.6)], fill=WATER, color=None)
            c.segment((x - r, 4.6), (x + r, 4.6), color="muted", width=0.8)
            if not clear:
                for i, (u, v) in enumerate(((-0.17, 0.14), (0.05, 0.1), (0.2, 0.2), (-0.25, 0.3), (-0.05, 0.27), (0.13, 0.36), (0.28, 0.42), (-0.17, 0.46), (0.02, 0.5), (0.2, 0.56), (-0.27, 0.6), (-0.08, 0.68), (0.1, 0.72))):
                    c.circle((x + u, y + v), 0.1, fill=SOLID, color="muted", width=0.5)
            c.path(wall, width=1.4)
            c.text((x, 0.75), words, pos="center", gap=0, size=SMALL)


assert tint and box
