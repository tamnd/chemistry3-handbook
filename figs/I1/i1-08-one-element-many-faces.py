"""I1, Chapter 8, Section 2: bonds between equal atoms, the solids of carbon, and the balance of diamond and graphite."""

import itertools
import math
import random

import numpy as np
from _i1_08 import DOWN, MARK, NUMBER, UP, box, model, near, page, say

from chb.figlib import FULL, figure, photo, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

DARK = el.colour("C")
R3 = math.sqrt(3)
A_DIAMOND, A_SHEET, GAP = 356.7, 246.1, 336.0         # pm: the edge of the cube, the cell of a sheet, the gap of the sheets
V_GRAPHITE, V_DIAMOND = 5.297, 3.417                  # cm3/mol
assert abs(A_DIAMOND * R3 / 4 - 154.5) < 0.1 and abs(A_SHEET / R3 - 142.1) < 0.1
assert abs(6.02214e23 * (A_DIAMOND * 1e-10) ** 3 / 8 - V_DIAMOND) < 0.004
assert abs(6.02214e23 * A_SHEET ** 2 * R3 / 2 * GAP * 1e-30 / 2 - V_GRAPHITE) < 0.02


def diamond(half):
    """The atoms of diamond in a block, (x, y, z) in pm around the middle of a cell, no farther than `half` from it."""
    out = []
    for i, j, k in itertools.product(range(-3, 4), repeat=3):
        for a, b, c in ((0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)):
            for s in (0, .25):
                p = A_DIAMOND * (np.array([i + a + s, j + b + s, k + c + s]) - 0.375)
                if max(abs(p)) <= half:
                    out.append(p)
    return out


def sheet(x, z, y=0.0, shift=0.0):
    """One sheet of graphite at the height y, no wider than x and no deeper than z from its middle."""
    out = []
    b = A_SHEET / R3
    for i, j in itertools.product(range(-9, 10), repeat=2):
        for s in (0, 1):
            p = np.array([A_SHEET * (i + j / 2), y, b * 1.5 * j + s * b + shift * b])
            if abs(p[0]) <= x and abs(p[2]) <= z:
                out.append(p)
    return out


def graphite(x, z, layers):
    return [p for n in range(layers) for p in sheet(x, z, (n - (layers - 1) / 2) * GAP, n % 2)]


def cage():
    """The 60 atoms of the cage in pm, with 146 on the rings of five and 140 between the rings of six, and those rings of five."""
    g = (1 + math.sqrt(5)) / 2
    v = [np.array(q, float) for a, b in itertools.product((-1, 1), repeat=2) for q in ((0, a, b * g), (a, b * g, 0), (b * g, 0, a))]
    edge = 140 + 2 * 146
    v = [p * edge / 2 for p in v]
    atoms, fives = [], []
    for p in v:
        ring = []
        for q in v:
            if 0 < np.linalg.norm(p - q) < edge * 1.01:
                ring.append(len(atoms))
                atoms.append(p + (q - p) * 146 / edge)
        fives.append(ring)
    assert len(atoms) == 60 and all(len(r) == 5 for r in fives)
    return atoms, fives


def tidy(points, limit, least=2):
    """The points that have at least so many neighbours."""
    while True:
        n = [0] * len(points)
        for i, j in near(points, limit):
            n[i] += 1
            n[j] += 1
        keep = [p for p, k in zip(points, n, strict=True) if k >= least]
        if len(keep) == len(points):
            return points
        points = keep


def balls(c, at, k, points, r, turn, tilt, limit=160, fade=0.6, stick=1.4, colours=None):
    model(c, at, k, [(p, "C", r) for p in points], near(points, limit), turn=turn, tilt=tilt, stick=stick, fade=fade, colours=colours)


@figure("i1-08-own-bond", size=(0.85 * FULL, 2.3), kind="graph",
        alt="Four groups of bars. The bond of an element to itself: carbon 331, silicon 199, germanium 162, tin 152 kJ/mol. Beside "
            "carbon a pale bar for the bond to oxygen, 327, as high as its neighbour. Beside silicon the pale bar has 466, "
            "more than twice its neighbour.")
def own_bond(c):
    page(c, 0.85 * FULL, 2.3)
    f = ph.Frame(c, (0, 8), (0, 500), box=(1.1, 1.05, 11.2, 5.1))
    f.axes("", "", "", "", xticks=[], yticks=(0, 100, 200, 300, 400, 500), over=0.15)
    c.label((1.2, 5.5), r"\text{kJ/mol}", pos="right", gap=0, size="footnotesize")
    rows = (("C", "C-C", 331, 327.4, 327), ("Si", "Si-Si", 199, NUMBER["Si-O in quartz"], 466),
            ("Ge", "Ge-Ge", 162, None, None), ("Sn", "Sn-Sn in gray tin", 152, None, None))
    for i, (s, name, p, o, op) in enumerate(rows):
        x = 0.3 + 2 * i
        for v, printed, x0, fill in ((NUMBER[name], p, x, tint(MARK, 0.15)), (o, op, x + 0.72, tint("#B45309", 0.72))):
            if v is None:
                continue
            a, b = f(x0, 0), f(x0 + 0.66, v)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=fill, width=0.7)
            c.label(((a[0] + b[0]) / 2, b[1]), say(v, printed), pos="above", gap=2, size="footnotesize")
        two = o is not None
        c.label(f(x + 0.33, 0), rf"\ce{{{s}-{s}}}", pos="below", gap=4, size="footnotesize")
        if two:
            c.label(f(x + 1.05, 0), rf"\ce{{{s}-O}}", pos="below", gap=4, size="footnotesize")
    for x, fill, words in ((1.6, tint(MARK, 0.15), "to its own kind"), (5.6, tint("#B45309", 0.72), "to oxygen")):
        c.polygon([(x, 0.1), (x + 0.28, 0.1), (x + 0.28, 0.34), (x, 0.34)], fill=fill, width=0.5)
        c.text((x + 0.38, 0.22), words, pos="right", gap=0, size="footnotesize")


@figure("i1-08-faces-of-carbon", size=(FULL, 1.95), kind="crystal",
        alt="Four models of black balls. Diamond: a block in which each ball has sticks to four others in all directions. Graphite: "
            "three flat sheets of rings of six with wide empty gaps. One sheet: flat rings of six. The cage: sixty balls in "
            "rings of five and six that close to a ball. Neighbours of each atom: 4, 3, 3, 3.")
def faces(c):
    page(c, FULL, 1.95)
    balls(c, (1.65, 2.95), 0.0036, tidy(diamond(290), 160), 0.1, 20, 14, stick=1.1)
    balls(c, (5.1, 2.95), 0.0034, tidy(graphite(330, 290, 3), 160), 0.09, 14, 16, stick=1.1)
    balls(c, (8.55, 2.95), 0.0034, tidy(sheet(330, 370), 160), 0.095, 10, 58, stick=1.1, fade=0.35)
    atoms, _ = cage()
    balls(c, (11.85, 2.95), 0.0037, atoms, 0.1, 20, 12, stick=1.1, fade=0.7)
    for x, words, n in ((1.65, "diamond", 4), (5.1, "graphite", 3), (8.55, "one sheet", 3), (11.85, "", 3)):
        if words:
            c.text((x, 0.85), words, pos="center", gap=0, size="footnotesize")
        else:
            c.label((x, 0.85), r"\ce{C60}", pos="center", gap=0, size="footnotesize")
        c.text((x, 0.32), f"{n} neighbours", pos="center", gap=0, size="footnotesize", color="muted")


@figure("i1-08-diamond-and-graphite-3d", size=(FULL, 2.7), kind="crystal",
        alt="Two blocks of black balls at one scale. Left, diamond: sticks in all directions, no plane without them, and a bond of "
            "154.5 pm. Right, graphite: four flat sheets of rings of six with nothing between them; the gap is 336 pm.")
def two_blocks(c):
    page(c, FULL, 2.7)
    k = 0.0055
    turn, tilt = 14, 9
    balls(c, (3.2, 3.75), k, tidy(diamond(430), 160), 0.13, turn, tilt, stick=1.7, fade=0.75)
    balls(c, (9.7, 3.75), k, tidy(graphite(420, 330, 4), 160), 0.13, turn, tilt, stick=1.7, fade=0.75)
    y = 3.75 + k * GAP * math.cos(math.radians(tilt)) * np.array([0.5, 1.5]) + 0.02
    ph.dimension(c, (12.75, y[0]), (12.75, y[1]), r"336")
    for x, words in ((3.2, "diamond"), (9.7, "graphite")):
        c.text((x, 0.25), words, pos="center", gap=0, size="footnotesize")
    c.segment((5.55, 0.25), (5.55 + 500 * k * 0.5, 0.25), width=2.2)
    c.label((5.55 + 250 * k, 0.25), r"250\ \mathrm{pm}", pos="right", gap=4, size="footnotesize")


@figure("i1-08-photo-graphite-stm", size=(0.6 * FULL, 3.1), kind="photograph",
        alt="A grey picture of the surface of graphite. Bright round spots stand in a regular pattern, each with six others "
            "around it at equal distances.")
def graphite_stm(c):
    photo.show(c, photo.read("graphite-stm"), 2.54 * 0.6 * FULL - 0.1)


@figure("i1-08-cage-of-sixty", size=(0.85 * FULL, 2.7), kind="molecule-3d",
        alt="Left, the cage of sixty carbon atoms from the front, with every ring of five filled in colour. Each ring of five has only "
            "rings of six around it. Right, one ring of five and the bonds on it: 146 pm on the ring, 140 pm on the bonds "
            "that leave it.")
def cage_of_sixty(c):
    page(c, 0.85 * FULL, 2.7)
    atoms, fives = cage()
    at, k, turn, tilt = (3.4, 3.4), 0.0083, 20, 12
    from _i1_08 import seen

    for r in fives:
        q = [seen(atoms[i], turn, tilt) for i in r]
        middle = sum(q) / 5
        order = sorted(q, key=lambda p: math.atan2(p[1] - middle[1], p[0] - middle[0]))
        front = middle[2] > 0
        c.polygon([(at[0] + k * p[0], at[1] + k * p[1]) for p in order], fill=tint(MARK, 0.35 if front else 0.88), color=None)
    balls(c, at, k, atoms, 0.15, turn, tilt, fade=0.8, stick=1.6)
    x, y, r = 9.2, 3.55, 1.15
    pts = [(x + r * math.cos(math.radians(90 + 72 * i)), y + r * math.sin(math.radians(90 + 72 * i))) for i in range(5)]
    side = math.dist(pts[0], pts[1])
    c.polygon(pts, fill=tint(MARK, 0.35), width=1.4, color="#6B7280")
    for i, p in enumerate(pts):
        d = side * 140 / 146
        u = (math.cos(math.radians(90 + 72 * i)), math.sin(math.radians(90 + 72 * i)))
        c.segment(p, (p[0] + d * u[0], p[1] + d * u[1]), width=2.6, color="#6B7280")
        c.circle((p[0] + d * u[0], p[1] + d * u[1]), 0.15, fill=tint(DARK, 0.5), width=0.5)
    for p in pts:
        c.circle(p, 0.15, fill=DARK, width=0.5)
    c.label((x, y), r"146\ \mathrm{pm}", pos="center", gap=0, size="footnotesize")
    c.label((pts[0][0], pts[0][1] + 0.65), r"140\ \mathrm{pm}", pos="right", gap=6, size="footnotesize")


@figure("i1-08-diamond-is-uphill", size=(0.95 * FULL, 2.6), kind="energy-profile",
        alt="Three levels on one scale: graphite at 0, diamond at 2.9, so near that the two lines are almost one height, and free "
            "atoms far above at 717 kJ/mol. A broken hill with a question mark stands between graphite and diamond. A round "
            "window shows the small step at a scale fifty times larger.")
def uphill(c):
    page(c, 0.95 * FULL, 2.6)
    k, low = 0.0068, 1.0
    top = low + k * NUMBER["C(g)"] if "C(g)" in NUMBER else low + k * 717
    c.segment((0.4, low), (2.9, low), width=1.8)
    c.segment((5.6, low + k * 2.9), (8.1, low + k * 2.9), width=1.8)
    c.segment((9.7, top), (12.4, top), width=1.8)
    c.text((1.65, low), "graphite", pos="below", gap=4, size="footnotesize")
    c.text((6.85, low), "diamond", pos="below", gap=4, size="footnotesize")
    c.text((11.05, top), "free atoms", pos="above", gap=4, size="footnotesize")
    xs = np.linspace(0, 1, 50)
    c.path([(2.9 + 2.7 * x, low + k * 2.9 * x + 2.6 * math.sin(math.pi * x) ** 2) for x in xs], dash="dashed", color="muted", width=1.2)
    c.label((4.25, low + 2.65), r"?", pos="above", gap=3, color="muted")
    c.line((8.1, low), (11.4, low))
    c.arrow((10.6, low), (10.6, top), color=UP, width=2.4)
    c.label((10.6, (low + top) / 2), r"717", pos="right", gap=5, color=UP)
    # the small step, fifty times larger
    x, y, big = 1.8, 4.4, 50 * k
    c.circle((x, y), 1.25, fill="#F4F6F8", color="muted", width=0.8)
    c.segment((x - 1.0, y - big * 1.45), (x, y - big * 1.45), width=1.8)
    c.segment((x, y + big * 1.45), (x + 1.0, y + big * 1.45), width=1.8)
    c.arrow((x + 0.12, y - big * 1.45), (x + 0.12, y + big * 1.45), color=UP, width=2.0)
    c.label((x + 0.12, y - 0.1), say(NUMBER.get("diamond over graphite, G", 2.9), 2.9, 1), pos="right", gap=4, color=UP, size="footnotesize")
    c.label((x + 1.3, y + 0.75), r"50\ \times", pos="right", gap=2, size="footnotesize")
    c.text((12.6, 0.2), "kJ/mol", pos="left", gap=0, size="footnotesize")


@figure("i1-08-pressure-and-balance", size=(0.85 * FULL, 2.5), kind="graph",
        alt="A graph of the Gibbs energy of the way from graphite to diamond over the pressure from 0 to 3 GPa. A straight line falls "
            "from 2.9 kJ/mol at zero pressure, passes zero at 1.5 GPa, and is at minus 2.7 at 3 GPa. Left of the crossing the "
            "field has the name graphite, right of it diamond.")
def balance(c):
    page(c, 0.85 * FULL, 2.5)
    f = ph.Frame(c, (0, 3), (-3, 3), box=(1.2, 0.65, 10.6, 5.5))
    dv = V_GRAPHITE - V_DIAMOND
    cross = 2.900 / dv
    assert abs(cross - 1.54) < 0.005
    for x0, x1, fill in ((0, cross, tint("#6B7280", 0.8)), (cross, 3, tint(UP, 0.86))):
        a, b = f(x0, -3), f(x1, 3)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=fill, color=None)
    f.axes("", "", "", "", xticks=(0, 1, 2, 3), yticks=(-3, -2, -1, 0, 1, 2, 3), grid=False, over=0.15)
    c.path([f(0, 2.9), f(3, 2.9 - 3 * dv)], width=2.0, color=DOWN)
    c.segment(f(cross, -3), f(cross, 0), dash="dashed", color="muted", width=0.8)
    c.circle(f(cross, 0), 0.1, fill=DOWN, width=0.6)
    c.label(f(cross, 0), r"1.5\ \mathrm{GPa}", pos="above right", gap=5, size="footnotesize")
    c.text(f(0.75, -2), "graphite is lower", pos="center", gap=0, size="footnotesize")
    c.text(f(2.3, 2), "diamond is lower", pos="center", gap=0, size="footnotesize")
    c.label((1.3, 5.95), r"\Delta G\ (\mathrm{kJ/mol})", pos="right", gap=0, size="footnotesize")
    c.label((10.7, 0.12), r"\text{pressure}\ (\mathrm{GPa})", pos="left", gap=0, size="footnotesize")


def flake(c, x, y, long, n, turn, gap=0.075):
    """A flake seen from its side: n sheets. It gives back the places along its upper face and the way up."""
    a = math.radians(turn)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.array([x, y])
    c.polygon([p - long / 2 * u, p + long / 2 * u, p + long / 2 * u + (n - 1) * gap * v, p - long / 2 * u + (n - 1) * gap * v],
              fill=tint(DARK, 0.75), color=None)
    for i in range(n):
        q = p + i * gap * v
        c.segment(q - long / 2 * u, q + long / 2 * u, color=DARK, width=1.3)
    return p, u, v, (n - 1) * gap


def water(c, p, rng):
    a = rng.uniform(0, 360)
    for d in (a - 52, a + 52):
        c.circle((p[0] + 0.085 * math.cos(math.radians(d)), p[1] + 0.085 * math.sin(math.radians(d))), 0.045, fill="white", color="ink", width=0.4)
    c.circle(p, 0.075, fill=el.colour("O"), color="ink", width=0.4)


@figure("i1-08-why-pencil-writes", size=(FULL, 2.45), kind="drawing",
        alt="Two pictures of the tip of a pencil over the fibres of paper, with flakes of graphite from the side, each a stack of "
            "lines. Left, in air: small molecules of water sit on all faces of the flakes, and the flakes lie apart. Right, in a "
            "vacuum: no water; the flakes touch and stand across each other.")
def pencil(c):
    page(c, FULL, 2.45)
    rng = random.Random(4)
    for x0, words, air in ((0.1, "in air", True), (6.9, "in a vacuum", False)):
        box(c, x0, 0.75, x0 + 6.45, 6.1, fill="#FBFBFA")
        # paper: fibres
        for i in range(9):
            y = 0.98 + 0.13 * i
            ph0, h = rng.uniform(0, 6), rng.uniform(0.05, 0.12)
            c.path([(x0 + 0.15 + 6.15 * t, y + h * math.sin(ph0 + 9 * t)) for t in np.linspace(0, 1, 40)], color="#CDBE9C", width=3.2)
        # the tip of the pencil, made of flakes
        tip = [(x0 + 3.9, 2.95), (x0 + 4.75, 2.95), (x0 + 6.3, 5.95), (x0 + 3.1, 5.95)]
        c.polygon(tip, fill=tint(DARK, 0.55), width=0.9)
        for i in range(7):
            y = 3.35 + 0.42 * i
            left = x0 + 3.9 - 0.8 * (y - 2.95) / 3 + 0.15
            right = x0 + 4.75 + 1.55 * (y - 2.95) / 3 - 0.15
            for d in (0, 0.08, 0.16):
                c.segment((left + 0.05 * (i % 2), y + d), (right - 0.1 * (i % 3), y + d), color=DARK, width=0.9)
        c.text((x0 + 0.3, 5.7), "pencil", pos="right", gap=0, size="footnotesize")
        c.segment((x0 + 1.45, 5.68), (x0 + 3.1, 5.4), color="muted", width=0.7)
        c.text((x0 + 0.3, 3.95), "flake", pos="right", gap=0, size="footnotesize")
        places = ((1.2, 2.5, 1.5, 5, 4), (2.95, 2.35, 1.3, 4, -6), (4.35, 2.42, 1.35, 5, 3)) if air else \
                 ((1.25, 2.6, 1.5, 5, 24), (2.35, 2.42, 1.4, 4, -30), (3.5, 2.5, 1.3, 5, 32), (4.45, 2.45, 1.2, 4, -8))
        for x, y, long, n, turn in places:
            p, u, v, high = flake(c, x0 + x, y, long, n, turn)
            if air:
                m = int(long / 0.24)
                for i in range(m):
                    s = (i - (m - 1) / 2) * 0.24
                    water(c, p + s * u + (high + 0.13) * v, rng)
                    water(c, p + s * u - 0.13 * v, rng)
        c.segment((x0 + 0.75, 3.75), (x0 + 1.05, 2.98 if air else 2.85), color="muted", width=0.7)
        if air:
            for i in range(4):
                water(c, (x0 + 4.0 + 0.23 * i, 2.98 - 0.13), rng)
            c.text((x0 + 1.75, 3.55), "water", pos="right", gap=0, size="footnotesize")
            c.segment((x0 + 2.1, 3.35), (x0 + 1.75, 3.02), color="muted", width=0.7)
        c.text((x0 + 3.2, 0.32), words, pos="center", gap=0, size="footnotesize")


@figure("i1-08-check-forever", size=(0.9 * FULL, 2.45), kind="drawing",
        alt="A ring with a stone, and five sentences with numbers. 1: At 25 degrees and the pressure of the air, diamond lies higher "
            "than graphite. 2: So a diamond turns into graphite within some thousand years. 3: Diamond stays forever because "
            "its bonds are the strongest there are. 4: In a fire a diamond can burn to CO2. 5: Diamond and graphite are two "
            "isotopes of carbon.")
def forever(c):
    page(c, 0.9 * FULL, 2.45)
    c.circle((1.25, 2.6), 0.95, fill=None, color="#B08D2E", width=4.0)
    c.polygon([(0.75, 4.25), (1.0, 4.55), (1.5, 4.55), (1.75, 4.25), (1.25, 3.58)], fill="#EAF4FB", width=0.9)
    c.path([(0.75, 4.25), (1.75, 4.25)], width=0.6)
    for a in (1.05, 1.45):
        c.path([(a, 4.25), (1.25, 3.58)], width=0.5)
    lines = ((r"At 25 °C and the pressure of the air, diamond lies", r"higher than graphite."),
             (r"So a diamond turns into graphite within some thousand years.",),
             (r"Diamond stays forever because its bonds are the", r"strongest there are."),
             (r"In a fire a diamond can burn to $\ce{CO2}$.",),
             (r"Diamond and graphite are two isotopes of carbon.",))
    y = 5.75
    for i, words in enumerate(lines, 1):
        c.circle((3.05, y), 0.24, fill=tint(MARK, 0.8), color=MARK, width=0.8)
        c.label((3.05, y), str(i), pos="center", gap=0, size="footnotesize")
        for w in words:
            c.label((3.5, y), w, pos="right", gap=0, size="footnotesize", math=False)
            y -= 0.5
        y -= 0.42
