"""I1, Chapter 13, opening and Section 1: zinc, cadmium and mercury, calomel, and the zinc finger."""

import math
import random

import numpy as np
from chb.figlib import FULL, figure, photo, tint
from chb.figlib import elements as el

from _i1_13 import DOWN, ION, MARK, NUMBER, STICK, UP, box, frame, page, rect, say, tiles, words, zinc_finger

COLOURS = "real"   # dark mode of the site keeps them

ROW12 = ("Zn", "Cd", "Hg")
MELT = {"Zn": 692.7, "Cd": 594.18, "Hg": 234.32}          # K, the free table of the U.S. Geological Survey
BOIL = {"Zn": 1180.2, "Cd": 1039.0, "Hg": 629.0}
DENSITY = {"Zn": 7.137, "Cd": 8.644, "Hg": 13.53}         # g/cm3 near 25 degrees


@figure("i1-13-opening-roof-rod-drop", size=(FULL, 1.75), kind="photograph",
        alt="Three photographs side by side. Left, a house front and two roofs in Paris under grey sheets of zinc, with windows and "
            "chimneys. Middle, a grey-white rod of cadmium. Right, one large shining drop of mercury at the bottom of a laboratory glass. Under them "
            "the melting points: 420, 321 and minus 39 degrees Celsius.")
def opening(c):
    page(c, FULL, 1.75)
    xs, low = tiles(c, [photo.read("photos/zinc-roof-paris"), photo.read("photos/cadmium-rod"), photo.read("photos/mercury-drop-in-glass")], 0.04, 4.4)
    for x, s, name, printed in zip(xs, ROW12, ("zinc", "cadmium", "mercury"), (420, 321, -39), strict=True):
        words(c, x, low - 0.3, name)
        c.label((x, low - 0.78), rf"\text{{melts at }} {say(MELT[s] - 273.15, printed)}\ \text{{°C}}", pos="center", gap=0, size="footnotesize")


@figure("i1-13-full-shell-below", size=(0.95 * FULL, 2.6), kind="graph",
        alt="A bar chart with two bars for each metal, in kJ/mol. For zinc the first two electrons cost 2640 together and the third one 3833. For "
            "cadmium 2499 and 3615. For mercury 2817 and 3328. The bar of the third electron is higher each time.")
def full_shell(c):
    page(c, 0.95 * FULL, 2.6)
    f = frame(c, (0, 3), (0, 4000), (1.2, 0.75, 9.2, 5.9), yticks=(0, 1000, 2000, 3000, 4000), name=r"\text{kJ/mol}")
    for n, (s, two, third) in enumerate(zip(ROW12, (2640, 2499, 2817), (3833, 3615, 3328), strict=True)):
        e = ION[s]
        rect(c, *f(n + 0.14, 0), *f(n + 0.48, e[0]), fill=tint(UP, 0.72))
        rect(c, *f(n + 0.14, e[0]), *f(n + 0.48, e[0] + e[1]), fill=tint(UP, 0.42))
        rect(c, *f(n + 0.54, 0), *f(n + 0.88, e[2]), fill=UP)
        c.label(f(n + 0.31, e[0] + e[1]), say(e[0] + e[1], two), pos="above", gap=2, size="footnotesize")
        c.label(f(n + 0.71, e[2]), say(e[2], third), pos="above", gap=2, size="footnotesize")
        words(c, f(n + 0.51, 0)[0], 0.38, {"Zn": "zinc", "Cd": "cadmium", "Hg": "mercury"}[s])
    for y, colour, name in ((4.6, UP, "third electron"), (3.7, tint(UP, 0.42), "second electron"), (2.8, tint(UP, 0.72), "first electron")):
        rect(c, 9.65, y - 0.16, 9.97, y + 0.16, fill=colour)
        words(c, 10.12, y, name, "right")


@figure("i1-13-group-12-table", size=(FULL, 3.5), kind="graph",
        alt="Six small graphs with one point each for zinc, cadmium and mercury. Density in grams per cubic centimetre: 7.14, 8.64, 13.53. Melting point "
            "in kelvin: 693, 594, 234. Boiling point in kelvin: 1180, 1039, 629. Heat to single atoms: 131, 112, 61 kJ/mol. The first two electrons: 2640, 2499, "
            "2817 kJ/mol, so the line falls and then rises. Standard potential: minus 0.76, minus 0.40, plus 0.85 volts, with a line at zero.")
def group_12(c):
    page(c, FULL, 3.5)
    heat = [say(NUMBER[f"{s} to atoms"], v) for s, v in zip(ROW12, (131, 112, 61), strict=True)]
    first = [say(NUMBER[f"{s}, first two"], v) for s, v in zip(ROW12, (2640, 2499, 2817), strict=True)]
    volts = [say(NUMBER[f"{s}, potential"], v, 2) for s, v in zip(ROW12, (-0.76, -0.40, 0.85), strict=True)]
    volts[2] = "+" + volts[2]
    panels = [("density, g/cm³", [DENSITY[s] for s in ROW12], [f"{DENSITY[s]:.2f}" for s in ROW12]),
              ("melting point, K", [MELT[s] for s in ROW12], [f"{MELT[s]:.0f}" for s in ROW12]),
              ("boiling point, K", [BOIL[s] for s in ROW12], [f"{BOIL[s]:.0f}" for s in ROW12]),
              ("heat to atoms, kJ/mol", [NUMBER[f"{s} to atoms"] for s in ROW12], heat),
              ("first two electrons, kJ/mol", [NUMBER[f"{s}, first two"] for s in ROW12], first),
              ("standard potential, V", [NUMBER[f"{s}, potential"] for s in ROW12], volts)]
    w, h = 4.3, 4.25
    for i, (name, ys, printed) in enumerate(panels):
        x0, y0 = 0.04 + (i % 3) * (w + 0.24), 8.75 - (i // 3 + 1) * h - (i // 3) * 0.1
        box(c, x0, y0, x0 + w, y0 + h - 0.05)
        words(c, x0 + w / 2, y0 + h - 0.4, name)
        low, high = min(ys), max(ys)

        def at(j, v, x0=x0, y0=y0, low=low, high=high):
            return x0 + 0.8 + 1.35 * j, y0 + 1.0 + 1.75 * (v - low) / (high - low)

        if low < 0:
            c.segment((x0 + 0.3, at(0, 0)[1]), (x0 + w - 0.3, at(0, 0)[1]), color="muted", width=0.8, dash="dashed")
            words(c, x0 + 0.42, at(0, 0)[1] + 0.24, "0", color="muted")
        c.path([at(j, v) for j, v in enumerate(ys)], color=MARK, width=1.8)
        for j, v in enumerate(ys):
            c.circle(at(j, v), 0.1, fill=el.colour(ROW12[j]), width=0.9)
            up = j == 0 and ys[1] < v or j == 1 and ys[2] < ys[0] or j == 2 and v > ys[1]
            c.label(at(j, v), printed[j], pos="above" if up else "below", gap=5, size="footnotesize")
            words(c, x0 + 0.8 + 1.35 * j, y0 + 0.25, ROW12[j], color="ink")


# ------------------------------------------------------------------------------------------------------- mercury
def crowd(x0, y0, x1, y1, r, seed=5):
    """Balls that touch now and then and have no order: a grid that is shaken until no two of them overlap."""
    rng = random.Random(seed)
    p = []
    for j in range(int((y1 - y0) / (1.8 * r)) + 1):
        for i in range(int((x1 - x0) / (2.12 * r)) + 1):
            p.append(np.array([x0 + r + (i + 0.5 * (j % 2)) * 2.12 * r + rng.uniform(-0.6, 0.6) * r, y0 + r + j * 1.8 * r + rng.uniform(-0.6, 0.6) * r]))
    for _ in range(400):
        for i in range(len(p)):
            for j in range(i):
                d = p[i] - p[j]
                n = float(np.linalg.norm(d))
                if n < 2.02 * r:
                    push = d / n * (2.02 * r - n) / 2
                    p[i], p[j] = p[i] + push, p[j] - push
            p[i] = np.array([min(max(p[i][0], x0 + r), x1 - r), max(p[i][1], y0 + r)])
    return [q for q in p if q[1] + r <= y1]


@figure("i1-13-three-views-mercury", size=(FULL, 1.95), kind="three-views",
        alt="Three views of mercury. Left, a photograph of one shining drop in a laboratory glass. Middle, single grey balls that touch and have no "
            "order, with two arrows that show how they slide past each other. Right, the symbol Hg with 80 protons and six rings of electrons: 2, 8, 18, 32, 18, 2.")
def three_views(c):
    page(c, FULL, 1.95)
    xs, low = tiles(c, [photo.read("photos/mercury-drop-in-glass")], 0.04, 4.9)
    box(c, 4.62, low, 8.92, 4.9)
    r = 0.33
    at = crowd(4.75, low + 0.1, 8.79, 4.75, r)
    for p in at:
        el.atom(c, p, "Hg", r=r, show="none")
    for a, b in (((6.0, 3.45), (7.5, 3.75)), ((7.6, 2.85), (6.1, 2.55))):
        c.arrow(a, b, color=MARK, width=2.4)
    x, y = 11.35, (4.9 + low) / 2
    shells = (2, 8, 18, 32, 18, 2)
    assert sum(shells) == 80
    for i, n in enumerate(shells):
        c.circle((x, y), 0.5 + 0.215 * i, fill=None, color=MARK if i == 5 else "muted", width=1.6 if i == 5 else 0.7)
    el.atom(c, (x, y), "Hg", r=0.4)
    for a in (35, 215):
        c.circle((x + 1.575 * math.cos(math.radians(a)), y + 1.575 * math.sin(math.radians(a))), 0.09, fill=MARK, width=0.4)
    words(c, xs[0], low - 0.35, "what you see")
    words(c, 6.77, low - 0.35, "what the atoms do")
    words(c, x, low - 0.35, "2, 8, 18, 32, 18, 2")
    words(c, xs[0], low - 0.8, "a liquid that shines")
    words(c, 6.77, low - 0.8, "they slide past each other")
    words(c, x, low - 0.8, "electrons in six shells")


@figure("i1-13-melting-of-the-row", size=(0.95 * FULL, 2.7), kind="graph",
        alt="The melting points of eight metals of the sixth row in kelvin, over their place in the row. Caesium 302, barium 1002, tungsten 3680, platinum 2042, "
            "gold 1336, mercury 234, lead 601 and bismuth 545. A dashed line at 298 kelvin marks the temperature of a room. Only mercury is below it.")
def row_melts(c):
    page(c, 0.95 * FULL, 2.7)
    f = frame(c, (0, 16), (0, 4000), (1.2, 0.75, 12.4, 6.0), yticks=(0, 1000, 2000, 3000, 4000), name=r"\text{melting point, K}")
    metals = (("Cs", 1, 301.66), ("Ba", 2, 1002), ("W", 6, 3680), ("Pt", 10, 2042), ("Au", 11, 1336.15), ("Hg", 12, 234.32), ("Pb", 14, 600.65), ("Bi", 15, 544.52))
    c.segment(f(0, 298.15), f(16, 298.15), color="muted", width=0.9, dash="dashed")
    for s, g, t in metals:
        c.segment(f(g, 0), f(g, t), color=tint(MARK, 0.35), width=2.6)
        c.circle(f(g, t), 0.13, fill=el.colour(s), width=0.9)
        c.label(f(g, t), f"{t:.0f}", pos="above", gap=5, size="footnotesize", color=MARK if s == "Hg" else "ink")
        words(c, f(g, 0)[0], 0.4, s, color=MARK if s == "Hg" else "ink")
    words(c, f(7.9, 0)[0], f(0, 520)[1], "a room", color="muted")


# ------------------------------------------------------------------------------------------------------- calomel
@figure("i1-13-two-atoms-one-ion", size=(FULL, 1.75), kind="drawing",
        alt="Four balls in one straight line: chlorine, mercury, mercury, chlorine. The two mercury atoms are 253 pm apart, and each "
            "chlorine is 243 pm from its mercury. Two dots between the mercury atoms are the shared pair of electrons.")
def two_atoms(c):
    page(c, FULL, 1.75)
    k, y = 0.0125, 2.65
    x = 13.46 / 2
    at = [x - k * (126.5 + 243), x - k * 126.5, x + k * 126.5, x + k * (126.5 + 243)]
    for a, b in zip(at, at[1:], strict=False):
        c.segment((a, y), (b, y), color=STICK, width=5)
    for p, s, r in zip(at, ("Cl", "Hg", "Hg", "Cl"), (0.85, 1.05, 1.05, 0.85), strict=True):
        el.atom(c, (p, y), s, r=r, size="small")
    for d in (-0.13, 0.13):
        c.circle((x, y + d), 0.085, fill="ink", width=0.4)
    for (a, b), t in zip(zip(at, at[1:], strict=False), (243, 253, 243), strict=True):
        c.arrow((a + 0.03, 1.1), (b - 0.03, 1.1), width=1.0, both=True)
        c.label(((a + b) / 2, 1.1), rf"{t}\ \mathrm{{pm}}", pos="below", gap=4, size="footnotesize")
    for p in at:
        c.segment((p, 0.95), (p, 1.55), color="muted", width=0.6)
    words(c, x, 4.05, "one bond between two atoms of mercury")


# --------------------------------------------------------------------------------------------------- the zinc finger
def spline(p, n=7):
    """A smooth line through the points (Catmull and Rom)."""
    p = [np.array(q, float) for q in p]
    p = [2 * p[0] - p[1], *p, 2 * p[-1] - p[-2]]
    out = []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3))
    return [*out, p[-2]]


@figure("i1-13-zinc-in-you", size=(0.95 * FULL, 2.9), kind="drawing",
        alt="A loop of a protein drawn as a thick line: two strands that turn back at the left, and a spiral of nearly four turns at the right. In the middle "
            "sits one large zinc ion. Four sticks go to it, two from yellow sulfur atoms and two from blue nitrogen atoms.")
def finger(c):
    page(c, 0.95 * FULL, 2.9)
    rows = zinc_finger()
    place = {(r["number"], r["atom"]): np.array([float(r[k]) for k in ("x_A", "y_A", "z_A")]) for r in rows}
    chain = [place[(str(n), "CA")] for n in range(33, 61)]
    assert len(chain) == 28
    zinc = place[("202", "ZN")]
    middle = np.mean(chain, axis=0)
    u, _, vt = np.linalg.svd(np.array(chain) - middle)
    if np.linalg.det(vt) < 0:
        vt[2] *= -1

    def see(p):
        return vt @ (p - middle)

    line = spline([see(p) for p in chain])
    k, x, y = 0.335, 4.75, 3.6
    parts = []
    for i, (a, b) in enumerate(zip(line, line[1:], strict=False)):
        colour = tint(MARK, 0.05) if i / 7 >= 13 else tint(DOWN, 0.15)
        parts.append(((a[2] + b[2]) / 2, "line", (a, b, colour)))
    sides = [("37", ("CA", "CB", "SG"), "S"), ("40", ("CA", "CB", "SG"), "S"), ("53", ("CA", "CB", "CG", "CD2", "NE2"), "N"), ("57", ("CA", "CB", "CG", "CD2", "NE2"), "N")]
    ring = ("CG", "ND1", "CE1", "NE2", "CD2")
    for number, names, last in sides:
        q = [see(place[(number, n)]) for n in names[:2]] + [see(place[(number, names[2])])]
        for a, b in zip(q, q[1:], strict=False):
            parts.append(((a[2] + b[2]) / 2 + 0.01, "stick", (a, b)))
        if last == "N":
            h = [see(place[(number, n)]) for n in ring]
            for a, b in zip(h, h[1:] + h[:1], strict=False):
                parts.append(((a[2] + b[2]) / 2 + 0.01, "stick", (a, b)))
            parts.append((h[1][2], "ball", (h[1], "N", 0.13)))
        end = see(place[(number, names[-1])])
        parts.append((end[2], "ball", (end, last, 0.24 if last == "S" else 0.2)))
        parts.append(((end[2] + see(zinc)[2]) / 2, "hold", (end, see(zinc))))
    parts.append((see(zinc)[2], "ball", (see(zinc), "Zn", 0.42)))
    for _, what, d in sorted(parts, key=lambda t: t[0]):
        if what == "ball":
            p, s, r = d
            el.atom(c, (x + k * p[0], y + k * p[1]), s, r=r, show="symbol" if s == "Zn" else "none")
        else:
            a, b = ((x + k * q[0], y + k * q[1]) for q in d[:2])
            if what == "line":
                e = 0.05 * (np.array(b) - np.array(a)) / math.dist(a, b)
                c.segment(a, b, color="ink", width=6.4)
                c.segment(a - e, b + e, color=d[2], width=5.0)
            else:
                c.segment(a, b, color="ink" if what == "hold" else STICK, width=1.4 if what == "hold" else 2.2, dash="dashed" if what == "hold" else "solid")
    for y0, s, name, r in ((5.6, "Zn", "zinc ion", 0.3), (4.75, "S", "sulfur, two", 0.22), (3.9, "N", "nitrogen, two hold", 0.18)):
        el.atom(c, (10.0, y0), s, r=r, show="none")
        words(c, 10.5, y0, name, "right")
    for y0, colour, name in ((3.05, tint(DOWN, 0.15), "strands"), (2.3, tint(MARK, 0.05), "spiral")):
        c.segment((9.72, y0), (10.28, y0), color="ink", width=6.4)
        c.segment((9.74, y0), (10.26, y0), color=colour, width=5.0)
        words(c, 10.5, y0, name, "right")
    c.segment((9.72, 1.3), (9.72 + 10 * k, 1.3), width=2.0)
    words(c, 9.72, 0.95, "1 nm", "right")


@figure("i1-13-check-main-or-transition", size=(0.9 * FULL, 1.55), kind="drawing",
        alt="Five cards. Calcium, 20, its ion Ca 2 plus. Manganese, 25, Mn 2 plus. Nickel, 28, Ni 2 plus. Copper, 29, Cu 2 plus. Zinc, 30, Zn 2 plus.")
def check_block(c):
    page(c, 0.9 * FULL, 1.55)
    w = 2.25
    for i, (s, z, name) in enumerate((("Ca", 20, "calcium"), ("Mn", 25, "manganese"), ("Ni", 28, "nickel"), ("Cu", 29, "copper"), ("Zn", 30, "zinc"))):
        x = 0.04 + i * (w + 0.19)
        box(c, x, 0.1, x + w, 3.8)
        c.label((x + 0.15, 3.45), str(z), pos="right", gap=0, size="footnotesize")
        el.atom(c, (x + w / 2, 2.45), s, r=0.62, size="small")
        words(c, x + w / 2, 1.35, name)
        c.label((x + w / 2, 0.62), rf"\mathrm{{{s}}}^{{2+}}", pos="center", gap=0, size="small")
