"""I3, Chapter 9, Section 2: the cube of methyllithium and smaller particles. fig:slk-cube, fig:slk-six-neighbours, fig:slk-one-pair, fig:slk-lines,
fig:slk-cluster-sizes, fig:slk-check-cube."""

import math

from _i3 import CARBON, DISC, EDGE, FLOOR, GIFT, METAL, OTHER, RIGHT, SHORE, SOFT, STAR, bold, ce, cross, flight, gift, hook, page, say
from _i3_01 import table
from _i3_09 import BEHIND, CARBONS, HYDROGENS, LITHIUMS, cube, words
from _i3_complex import Mol, draw, laid, seen
from chb.figlib import FULL, figure, tint


@figure("i3-09-cube-of-lithium-and-carbon", size=(FULL, 3.1), aspect="auto", kind="molecule-3d",
        alt="A cube with four lithium atoms and four carbon atoms at the corners in turn. Each carbon atom also has three hydrogen atoms, which point away from the "
            "cube.")
def the_cube(c):
    page(c, FULL, 3.1)
    draw(c, (4.4, 3.95), cube(), 48, 24, 1.0, letters=("Li", "C"), size=0.85, stick=3.4)
    words(c, 8.6, 5.7, ("four lithium atoms", "four carbon atoms", "twelve edges"), step=0.6, pos="right")
    words(c, 8.6, 3.5, ("lithium to carbon", "223 to 227 pm in this cube"), step=0.5, pos="right", color="mutedtext")
    words(c, 8.6, 2.2, ("The small balls", "are hydrogen atoms."), step=0.5, pos="right", color="mutedtext")


@figure("i3-09-carbon-with-six-neighbours", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="A carbon atom with three lithium atoms on the left and three hydrogen atoms on the right. Behind the hydrogen atoms, further away, stands a fourth "
            "lithium atom in a pale tone with a dashed line.")
def six(c):
    page(c, FULL, 2.35)
    m = Mol().atom("C", CARBONS[0])
    for p in LITHIUMS[1:]:
        m.atom("Li", p, 0)
    for p in HYDROGENS[:3]:
        m.atom("H", p, 0)
    m.atom("Li", BEHIND)
    m = laid((m.atoms, m.bonds), CARBONS[0], (0, 0, -1), (0.3, 1, 0))
    o, k = (5.3, 3.55), 1.12
    end = seen(m.atoms[7][1], 30, 18)
    c.segment((o[0] + 0.2 * k * end[0], o[1] + 0.2 * k * end[1]), (o[0] + 0.78 * k * end[0], o[1] + 0.78 * k * end[1]), color=SHORE, width=1.3, dash="dashed")
    draw(c, o, m, 30, 18, k, letters=("Li", "C", "H"), size=0.85, stick=3.4, pale=(7,))
    words(c, 2.5, 0.75, ("three of the cube",), color=METAL)
    words(c, 6.3, 0.75, ("three hydrogens",), color="#B45309")
    words(c, 10.3, 0.75, ("one of the next cube, 241 pm away",), color="mutedtext")
    words(c, 9.7, 4.6, ("three pairs for hydrogen,", "one pair for all the rest"), step=0.5, pos="right")


@figure("i3-09-one-pair-for-four-atoms", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="On the left a carbon atom above a triangle of three lithium atoms, with one cloud of carbon that points to the middle of the triangle. On the right "
            "levels: three clouds of lithium lie high, the cloud of carbon lower. Together they give one low level with a pair and three empty levels above.")
def one_pair(c):
    page(c, FULL, 2.5)
    top, tri = (2.6, 4.9), ((1.2, 2.2), (4.0, 2.2), (2.85, 1.35))
    c.polygon(tri, fill=SOFT, color=SHORE, width=1.0)
    lens = [(2.68 + 0.62 * math.sin(math.pi * t) ** 0.8 * s, 4.75 - 2.95 * t) for s, ts in ((1, range(41)), (-1, range(40, -1, -1))) for t in (k / 40 for k in ts)]
    c.polygon(lens, fill=tint(GIFT, 0.72), color=GIFT, width=1.2)
    gift(c, 2.6, 3.35, 2)
    for p, t in ((top, "C"), *((q, "Li") for q in tri)):
        c.circle(p, 0.3, fill=tint(CARBON, 0.62) if t == "C" else DISC, color=CARBON if t == "C" else EDGE, width=1.1)
        c.label(p, rf"\mathrm{{{t}}}", pos="center", gap=0, tick=True)
    say(c, 2.7, 0.6, "one cloud, one pair, four atoms")
    c.arrow((5.75, 1.2), (5.75, 5.7), color="ink", width=1.0)
    say(c, 5.95, 5.75, "energy", pos="right", color="mutedtext")
    flight(c, 7.35, 4.35, 3, METAL, w=0.45)
    words(c, 7.35, 4.75, ("three of lithium",), size="small")
    flight(c, 12.4, 2.75, 1, FLOOR, ["ud"], w=0.7)
    words(c, 12.45, 2.3, ("one of", "carbon"), size="small")
    flight(c, 9.95, 5.0, 3, STAR, w=0.42)
    say(c, 9.95, 5.45, "empty", size="small")
    flight(c, 9.95, 1.6, 1, FLOOR, ["ud"], w=0.7)
    say(c, 9.95, 1.15, "one low level, one pair", size="small")
    for a, b in (((8.2, 4.35), (9.2, 5.0)), ((8.2, 4.35), (9.6, 1.6)), ((12.0, 2.75), (10.7, 5.0)), ((12.0, 2.75), (10.35, 1.6))):
        c.segment(a, b, color=SHORE, width=0.8, dash="dashed")


def flat_cube(x, y, s=1.75, d=(1.0, 0.45)):
    """The corners of a drawn cube with their kind, and its twelve edges."""
    p = [(x + s * (i & 1) + d[0] * (i >> 2 & 1), y + s * (i >> 1 & 1) + d[1] * (i >> 2 & 1)) for i in range(8)]
    kind = ["Li" if bin(i).count("1") % 2 else "C" for i in range(8)]
    edges = [(i, i | b) for i in range(8) for b in (1, 2, 4) if not i & b]
    return p, kind, edges


@figure("i3-09-lines-that-mislead", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three drawings of the same cube. On the left each of twelve thick edges has two dots, marked with a cross. In the middle four lenses reach from each "
            "carbon atom into the cube, each with two dots, marked with a hook. On the right thin grey edges only, marked as neighbours.")
def lines(c):
    page(c, FULL, 2.2)
    for k, x in enumerate((0.8, 5.35, 9.9)):
        p, kind, edges = flat_cube(x, 2.15)
        for i, j in edges:
            c.segment(p[i], p[j], color="#7B8797" if k == 0 else "#CBD5E1", width=2.6 if k == 0 else 1.2)
        if k == 0:
            for i, j in edges:
                m, d = [(a + b) / 2 for a, b in zip(p[i], p[j], strict=True)], math.dist(p[i], p[j])
                u = [(b - a) / d for a, b in zip(p[i], p[j], strict=True)]
                for s in (-0.1, 0.1):
                    c.circle((m[0] + s * u[0], m[1] + s * u[1]), 0.07, fill=OTHER, color=OTHER, width=0.5)
        mid = [sum(q[t] for q in p) / 8 for t in (0, 1)]
        if k == 1:
            for i in range(8):
                if kind[i] == "C":
                    near = [p[i ^ b] for b in (1, 2, 4)]
                    goal = [0.75 * sum(q[t] for q in near) / 3 + 0.25 * mid[t] for t in (0, 1)]
                    d = math.dist(p[i], goal)
                    u = [(b - a) / d for a, b in zip(p[i], goal, strict=True)]
                    pts = []
                    for t in [n / 24 for n in range(25)] + [n / 24 for n in range(24, -1, -1)]:
                        side = (1 if len(pts) < 25 else -1) * 0.24 * math.sin(math.pi * t) ** 0.7
                        pts.append((p[i][0] + u[0] * d * t - u[1] * side, p[i][1] + u[1] * d * t + u[0] * side))
                    c.polygon(pts, fill=tint(GIFT, 0.65), color=GIFT, width=1.0)
                    for t in (0.6, 0.78):
                        c.circle((p[i][0] + u[0] * d * t, p[i][1] + u[1] * d * t), 0.065, fill=GIFT, color=GIFT, width=0.5)
        for q, t in zip(p, kind, strict=True):
            c.circle(q, 0.23, fill=tint(CARBON, 0.62) if t == "C" else DISC, color=CARBON if t == "C" else EDGE, width=1.0)
            c.label(q, rf"\mathrm{{{t}}}", pos="center", gap=0, size="small", tick=True)
    for x, a, b in ((2.15, "a line for a pair", "twelve claimed, four there"), (6.7, "a lens for a pair", "four pairs"), (11.25, "a line for a neighbour", "claims no pair")):
        say(c, x, 1.3, bold(a))
        say(c, x, 0.75, b, color="mutedtext")
    cross(c, 0.4, 4.9)
    hook(c, 5.0, 4.9)
    hook(c, 9.55, 4.9)


SIZES = (("methyl", (), (4,), (4,)), (r"\textit{n}-butyl", (6,), (4,), (4, 2)), (r"\textit{sec}-butyl", (6, 4), (), ()), (r"\textit{tert}-butyl", (4,), (), (1,)))


def flock(c, x, y, n, r=0.115):
    """n formulas that stand together, as small discs."""
    spots = {1: ((0, 0),), 2: ((-1, 0), (1, 0)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1)), 6: ((-2, -1), (0, -1), (2, -1), (-2, 1), (0, 1), (2, 1))}[n]
    c.rounded_rect(x - 0.17 * max(abs(a) for a, _ in spots) - 0.2, y - 0.36, x + 0.17 * max(abs(a) for a, _ in spots) + 0.2, y + 0.36, 0.1, color=SHORE, width=0.8, fill="white")
    for a, b in spots:
        c.circle((x + 0.17 * a, y + 0.16 * b), r, fill=tint(METAL, 0.5), color=METAL, width=0.8)


@figure("i3-09-cube-pair-single", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table with the number of formulas in one particle. Methyl: ether 4, THF 4. Normal butyl: pentane 6, ether 4, THF 4 and 2. Secondary butyl: pentane 6 "
            "and 4. Tertiary butyl: pentane 4, THF 1. The other fields are empty.")
def sizes(c):
    page(c, FULL, 2.0)
    xs, h = (0.15, 3.6, 6.85, 10.1, 13.35), 0.92
    c.rounded_rect(xs[0], 4.2, xs[-1], 4.85, 0.05, color=None, fill=tint(SHORE, 0.72))
    for k, t in enumerate(("carbon group", "in pentane", "in ether", "in THF")):
        say(c, 0.3 if k == 0 else (xs[k] + xs[k + 1]) / 2, 4.52, bold(t), pos="right" if k == 0 else "center")
    for i, (name, *cells) in enumerate(SIZES):
        y = 4.2 - (i + 0.5) * h
        say(c, 0.3, y, name, pos="right")
        for k, cell in enumerate(cells):
            x = (xs[k + 1] + xs[k + 2]) / 2
            for j, n in enumerate(cell):
                at = x + (0 if len(cell) == 1 else 1.5 * j - 0.75)
                flock(c, at + 0.18, y, n)
                say(c, at - (0.62 if n == 6 else 0.45), y, str(n))
        c.segment((xs[0], y - h / 2), (xs[-1], y - h / 2), color=SHORE, width=0.7)


@figure("i3-09-check-count-the-cube", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="A table of four particles. A group of six: 6 lithium atoms, 6 carbon groups, 18 contacts. A cube with ether: 4, 4, 12. A pair in THF: 2, 2, 4. A single "
            "one in THF: 1, 1, 1.")
def check_cube(c):
    page(c, FULL, 1.65)
    rows = [("particle", "lithium", "carbon groups", "contacts Li to C"), ("a group of six, in pentane", "6", "6", "18"), ("a cube, in ether", "4", "4", "12"),
            ("a pair, in THF", "2", "2", "4"), ("a single one, in THF", "1", "1", "1")]
    table(c, 0.15, 3.95, (4.9, 2.3, 2.9, 3.1), rows, h=0.74, size="normalsize")
