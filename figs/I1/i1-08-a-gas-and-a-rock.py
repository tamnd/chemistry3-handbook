"""I1, Chapter 8, Section 1: molecule or frame, the bill of the bonds, and what the second pair brings."""

import math
import random

import numpy as np
from _i1_08 import DOWN, MARK, NUMBER, UP, box, cross, model, near, page, quartz, say, step

from chb.figlib import FULL, figure, table, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

NINE = 0.9 * FULL
CO = 327.4         # kJ/mol: the single bond of methanol, from Volume P1
CO2, SIO2 = 2 * NUMBER["C=O in CO2"], 2 * NUMBER["Si=O in SiO2 gas"]
CO_FRAME, SIO_FRAME = 4 * CO, 4 * NUMBER["Si-O in quartz"]


def triatomic(c, x, y, s="C", turn=0.0, r=0.2, arm=0.55, show="mark"):
    """A molecule O=E=O around (x, y)."""
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for q in (-1, 1):
        for d in (-0.05, 0.05):
            c.segment((x - d * v, y + d * u), (x + q * arm * u - d * v, y + q * arm * v + d * u), width=1.0, color="#6B7280")
    for q in (-1, 1):
        el.atom(c, (x + q * arm * u, y + q * arm * v), "O", r=r, show=show)
    el.atom(c, (x, y), s, r=r * 1.15, show="none")


def net(c, x, y, nx, ny, s, middle="Si", r=0.2, seed=3, shake=0.05, tails=True, ghost=False):
    """A frame drawn flat: a middle atom at each point of a grid with its lower left corner at (x, y), oxygen on each bond."""
    rng = random.Random(seed)
    at = {(i, j): (x + s * i + rng.uniform(-shake, shake), y + s * j + rng.uniform(-shake, shake)) for i in range(nx) for j in range(ny)}
    ends = []
    for (i, j), p in at.items():
        for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            q = at.get((i + di, j + dj))
            if q is None and tails:
                q = (p[0] + 0.62 * s * di, p[1] + 0.62 * s * dj)
                c.segment(p, q, color="#6B7280", width=1.4)
                ends.append((p[0] + 0.5 * s * di, p[1] + 0.5 * s * dj))
            elif q is not None and (di, dj) in ((1, 0), (0, 1)):
                c.segment(p, q, color="#6B7280", width=1.4)
                ends.append(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2))
    for p in ends:
        el.atom(c, p, "O", r=0.62 * r, show="none")
    for p in at.values():
        if ghost:
            c.circle(p, r, fill=tint(el.colour(middle), 0.5), color="ink", width=0.6, dash="dashed")
        else:
            el.atom(c, p, middle, r=r, show="none")
    return at


@figure("i1-08-three-views-quartz", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of sand. What you see: a heap of yellowish grains. What the particles do: a frame of large pale "
            "balls and red balls, where each pale ball has sticks to four red ones and each red ball joins two pale ones. "
            "What the symbols say: the formula SiO2, one silicon for two oxygens, a ratio and no molecule.")
def three_views_quartz(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    rng = random.Random(11)
    rows = ((0.95, 9, 0.62), (1.75, 8, 0.6), (2.55, 7, 0.58), (3.3, 5, 0.55), (4.0, 3, 0.5), (4.6, 1, 0.5))
    for y, n, r in rows:
        for i in range(n):
            x = 5.0 + (i - (n - 1) / 2) * 0.98 + rng.uniform(-0.08, 0.08)
            m = rng.randint(6, 8)
            a0 = rng.uniform(0, 360)
            pts = [(x + r * rng.uniform(0.82, 1.05) * math.cos(math.radians(a0 + 360 * k / m)),
                    y + 0.92 * r * rng.uniform(0.82, 1.05) * math.sin(math.radians(a0 + 360 * k / m))) for k in range(m)]
            see.polygon(pts, fill=rng.choice(("#EAD9A8", "#F2E6C2", "#E0CB90", "#F6EFD9")), color="#8A7336", width=0.6)
    # a piece of quartz around one silicon atom
    atoms = quartz((3, 3, 3))
    middle = np.mean([p for p, _ in atoms], axis=0)
    hub = min((p for p, s in atoms if s == "Si"), key=lambda p: np.linalg.norm(p - middle))
    si = [p for p, s in atoms if s == "Si" and np.linalg.norm(p - hub) < 480]
    keep = [(p, "Si") for p in si] + [(p, "O") for p, s in atoms if s == "O" and min(np.linalg.norm(p - q) for q in si) < 170]
    place = [p - hub for p, _ in keep]
    bonds = [(i, j) for i, j in near(place, 170) if keep[i][1] != keep[j][1]]
    balls = [(p, s, 0.62 if s == "Si" else 0.36) for p, (_, s) in zip(place, keep, strict=True)]
    model(do, (5.0, 4.7), 0.0083, balls, bonds, turn=12, tilt=10, stick=1.8, fade=0.55)
    symbols.label((5.0, 6.4), r"\mathrm{SiO_2}", pos="center", size="Large")
    symbols.text((5.0, 4.5), "one silicon", pos="center", gap=0)
    symbols.text((5.0, 3.6), "for two oxygens", pos="center", gap=0)
    symbols.text((5.0, 2.1), "a ratio, no molecule", pos="center", gap=0, size="footnotesize")


@figure("i1-08-two-ways-to-pay", size=(FULL, 3.2), kind="energy-profile",
        alt="Two diagrams on one scale. At the top of each stand the free atoms, one of carbon or silicon and two of oxygen. "
            "Carbon: down to the small molecule 1609, down to a frame only 1310, so the molecule is lower. Silicon: down to "
            "the small molecule 1276, down to the frame 1865, so the frame is lower. All in kJ/mol.")
def two_ways_to_pay(c):
    page(c, FULL, 3.2)
    k, top = 0.00305, 7.15
    cases = (("C", r"\mathrm{C + 2\,O}", CO2, 1609, CO_FRAME, 1310), ("Si", r"\mathrm{Si + 2\,O}", SIO2, 1276, SIO_FRAME, 1865))
    for i, (s, free, mol, mol_p, frame, frame_p) in enumerate(cases):
        x = 0.2 + 6.85 * i
        c.segment((x, top), (x + 6.2, top), width=1.6)
        c.label((x + 3.1, top), free, pos="above", gap=4)
        for x1, e, p, words in ((x + 0.2, mol, mol_p, r"2 \times 2"), (x + 3.3, frame, frame_p, r"4 \times 1")):
            y = top - k * e
            best = e == max(mol, frame)
            step(c, x1 + 0.55, top, y, say(e, p, 0, 0.6), width=3.0 if best else 1.6, pos="right", gap=5, color=DOWN if best else "muted", size="")
            c.segment((x1, y), (x1 + 2.6, y), width=2.4 if best else 1.4, color="ink" if best else "muted")
        ym, yf = top - k * mol, top - k * frame
        triatomic(c, x + 1.5, ym - 0.42, s, r=0.19)
        c.text((x + 1.5, ym - 0.75), "molecule", pos="below", gap=1, size="footnotesize")
        for a, b in ((0, 0), (0.62, 0), (1.24, 0)):
            c.segment((x + 3.72 + a, yf - 0.42 + b), (x + 4.34 + a, yf - 0.42 + b), color="#6B7280", width=1.3)
        c.segment((x + 3.45, yf - 0.42), (x + 5.9, yf - 0.42), color="#6B7280", width=1.3)
        for a in (0, 1):
            xa = x + 4.1 + 1.1 * a
            c.segment((xa, yf - 0.12), (xa, yf - 0.72), color="#6B7280", width=1.3)
            el.atom(c, (xa, yf - 0.42), s, r=0.19, show="none")
        for a in (3.55, 4.65, 5.75):
            el.atom(c, (x + a, yf - 0.42), "O", r=0.13, show="none")
        c.text((x + 4.65, yf - 0.75), "frame", pos="below", gap=1, size="footnotesize")
    c.text((0.2, 0.18), "kJ/mol", pos="right", gap=0, size="footnotesize")


@figure("i1-08-what-breaks", size=(NINE, 2.3), kind="energy-profile",
        alt="Two steps up on one scale, each from a solid to single molecules in a gas. Dry ice: a tiny step of 25 kJ/mol; "
            "the molecules in the solid are the same as in the gas. Quartz: a step of 589; the solid is a frame, and the gas "
            "has single molecules O=Si=O.")
def what_breaks(c):
    page(c, NINE, 2.3)
    w = 2.54 * NINE
    k, low = 0.0053, 1.45
    for i, (e, p, words) in enumerate(((25.2, 25, "dry ice"), (NUMBER["SiO2 gas over quartz"], 589, "quartz"))):
        x = 0.2 + 6.1 * i
        c.segment((x, low), (x + 2.6, low), width=1.6)
        c.segment((x + 2.4, low + k * e), (x + 5.6, low + k * e), width=1.6)
        if i:
            step(c, x + 2.5, low, low + k * e, say(e, p, 0, 0.6), pos="right", at=0.55, width=2.6, size="")
        else:
            c.label((x + 2.7, low + k * e), say(e, p, 0, 0.6), pos="above", gap=3, color=UP)
        c.text((x + 1.3, 0.3), words, pos="center", gap=0, size="footnotesize")
        for a, (dx, dy, t) in enumerate(((3.9, 0.45, 25), (5.0, 0.55, -40))):
            y0 = low + k * e
            triatomic(c, x + dx, y0 + dy + 0.12 * a, "C" if i == 0 else "Si", turn=t, r=0.15, arm=0.42, show="none")
    for a, b, t in ((0.55, 1.08, 15), (1.5, 1.08, -15), (2.45, 1.08, 15), (0.55, 0.7, -15), (1.5, 0.7, 15), (2.45, 0.7, -15)):
        triatomic(c, a, b, "C", turn=t, r=0.1, arm=0.29, show="none")
    net(c, 6.3 + 0.55, 0.78, 4, 1, 0.5, r=0.12, shake=0.02)
    c.text((w - 0.05, low + 0.15), "kJ/mol", pos="above left", gap=0, size="footnotesize")


@figure("i1-08-misconception-sio2-molecule", size=(FULL, 2.35), kind="crystal",
        alt="Two pictures of sand. Left, crossed out in red: a heap of separate molecules, each a pale ball between two red "
            "ones. Right: one net in which every pale ball has four red neighbours and every red ball two pale ones, with "
            "open ends at the edge.")
def misconception(c):
    page(c, FULL, 2.35)
    box(c, 0.1, 0.1, 6.55, 5.87)
    box(c, 6.9, 0.1, 13.36, 5.87)
    rng = random.Random(5)
    for i in range(4):
        for j in range(6):
            triatomic(c, 0.95 + 1.55 * i + (0.2 if j % 2 else 0), 0.7 + 0.93 * j, "Si", turn=rng.uniform(-25, 25), r=0.17, arm=0.43, show="none")
    cross(c, 0.4, 0.4, 6.25, 5.57)
    net(c, 7.95, 0.95, 5, 5, 1.05, r=0.23)


@figure("i1-08-second-pair", size=(FULL, 2.6), kind="graph",
        alt="Left, bars: for carbon the second pair on one oxygen brings 477, a new single bond 327; for silicon 172 against 466. "
            "Right, a graph of the sideways overlap of two clouds over the distance from 100 to 200 pm. The curve of silicon "
            "with oxygen lies above the one of carbon with oxygen. At 116 pm carbon has 0.21, and at 151 pm silicon has 0.18.")
def second_pair(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 4), (0, 600), box=(1.15, 0.95, 5.75, 5.6))
    f.axes("", "", "", "", xticks=[], yticks=(0, 200, 400, 600), over=0.2)
    c.label((1.35, 5.95), r"\text{kJ/mol}", pos="right", gap=0, size="footnotesize")
    co, sio = CO, NUMBER["Si-O in quartz"]
    data = ((NUMBER["C=O in CO2"] - co, 477), (co, 327), (NUMBER["Si=O in SiO2 gas"] - sio, 172), (sio, 466))
    for i, (v, p) in enumerate(data):
        x = 0.35 + 0.75 * (i % 2) + 1.95 * (i // 2)
        a, b = f(x, 0), f(x + 0.7, v)
        second = i % 2 == 0
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(MARK if second else "#B45309", 0.25 if second else 0.7), width=0.7)
        c.label(((a[0] + b[0]) / 2, b[1]), say(v, p, 0, 0.6), pos="above", gap=2, size="footnotesize")
    for x, words in ((1.1, "carbon"), (3.05, "silicon")):
        c.text(f(x, 0), words, pos="below", gap=4, size="footnotesize")
    for y, fill, words in ((0.12, tint(MARK, 0.25), "second pair"), (0.12, tint("#B45309", 0.7), "new single bond")):
        x = 0.9 if words[0] == "s" else 3.25
        c.polygon([(x, y), (x + 0.28, y), (x + 0.28, y + 0.24), (x, y + 0.24)], fill=fill, width=0.5)
        c.text((x + 0.35, y + 0.12), words, pos="right", gap=0, size="footnotesize")
    g = ph.Frame(c, (100, 200), (0, 0.3), box=(7.8, 0.95, 12.3, 5.6))
    g.axes("", "", "", "", xticks=(100, 120, 140, 160, 180, 200), yticks=(0, 0.1, 0.2, 0.3), over=0.2)
    c.label((8.0, 5.95), r"\text{sideways overlap}", pos="right", gap=0, size="footnotesize")
    c.label((10.05, 0.25), r"\text{distance}\ (\mathrm{pm})", pos="center", gap=0, size="footnotesize")
    carbon, oxygen, silicon = (2, 1.625), (2, 2.275), (3, 4.15 / 3)
    assert abs(overlap(2, 1.0, 2, 1.0, 4 * 52.917721) - math.exp(-4) * (1 + 4 + 0.4 * 16 + 64 / 15)) < 1e-9
    assert round(overlap(*silicon, *oxygen, 160), 2) == 0.16 and round(overlap(*carbon, *oxygen, 160), 2) == 0.10
    for atom, colour, name, at, dash in ((carbon, "ink", r"\mathrm{C{-}O}", 180, "solid"), (silicon, "#B45309", r"\mathrm{Si{-}O}", 168, "solid")):
        xs = [x for x in np.linspace(100, 200, 201) if overlap(*atom, *oxygen, x) <= 0.3]
        ys = [overlap(*atom, *oxygen, x) for x in xs]
        at = min(range(len(xs)), key=lambda i: abs(xs[i] - at))
        c.path(g.pts(xs, ys), color=colour, width=1.8, dash=dash)
        c.label(g(xs[at], ys[at]), name, pos="above right" if colour != "ink" else "below left", gap=3, color=colour)
    for x, atom, colour in ((116, carbon, "ink"), (151, silicon, "#B45309")):
        y = overlap(*atom, *oxygen, x)
        c.segment(g(x, 0), g(x, y), dash="dashed", color="muted", width=0.7)
        c.circle(g(x, y), 0.1, fill=colour, color="ink", width=0.6)
        c.label(g(x, 0), str(x), pos="above right", gap=2, size="footnotesize", color=colour)


def overlap(n1, z1, n2, z2, pm):
    """The overlap of two Slater clouds side by side (pi), with the quantum numbers n, the exponents z and a distance in pm."""
    r = pm / 52.917721
    x, w = np.polynomial.legendre.leggauss(80)
    t, wt = np.polynomial.laguerre.laggauss(50)
    a = (z1 + z2) * r / 2
    m, v = np.meshgrid(1 + t / a, x, indexing="ij")
    weight = np.outer(wt * np.exp(t) / a, w)
    ra, rb = r / 2 * (m + v), r / 2 * (m - v)
    ca, cb = (1 + m * v) / (m + v), (1 - m * v) / (m - v)
    norm = (2 * z1) ** (n1 + 0.5) / math.sqrt(math.factorial(2 * n1)) * (2 * z2) ** (n2 + 0.5) / math.sqrt(math.factorial(2 * n2))
    f = norm * ra ** (n1 - 1) * rb ** (n2 - 1) * np.exp(-z1 * ra - z2 * rb)
    across = 0.75 * np.sqrt(np.clip(1 - ca ** 2, 0, None)) * np.sqrt(np.clip(1 - cb ** 2, 0, None))
    return float((f * across * (r / 2) ** 3 * (m ** 2 - v ** 2) * weight).sum())


@figure("i1-08-silicone-and-ketone", size=(FULL, 1.75), kind="structure",
        alt="Left, acetone: a carbon atom with a double bond to one oxygen and single bonds to two methyl groups, and there it ends. "
            "Right, a piece of a silicone: silicon and oxygen in turn in a long chain, with two methyl groups on each "
            "silicon atom and open ends on both sides.")
def silicone_and_ketone(c):
    page(c, FULL, 1.75)
    x, y = 1.9, 2.15

    def atom(p, tex, size=""):
        c.label(p, tex, pos="center", size=size)

    def bond(p, q, a=0.24, b=0.24, double=False):
        p, q = np.array(p), np.array(q)
        u = (q - p) / np.linalg.norm(q - p)
        n = np.array([-u[1], u[0]]) * 0.055
        for d in ((-1, 1) if double else (0,)):
            c.segment(p + a * u + d * n, q - b * u + d * n, width=1.1)

    atom((x, y), r"\mathrm{C}")
    atom((x, y + 1.05), r"\mathrm{O}")
    bond((x, y), (x, y + 1.05), double=True)
    for q in (-1, 1):
        atom((x + q * 1.05, y - 0.6), r"\mathrm{CH_3}" if q > 0 else r"\mathrm{H_3C}")
        bond((x, y), (x + q * 1.05, y - 0.6), b=0.42)
    c.text((x, 0.35), "a ketone", pos="center", gap=0, size="footnotesize")
    x0, dx = 5.45, 0.98
    for i in range(8):
        px = x0 + dx * i
        if i % 2 == 0:
            atom((px, y), r"\mathrm{O}")
        else:
            atom((px, y), r"\mathrm{Si}")
            for q in (-1, 1):
                atom((px, y + q * 0.95), r"\mathrm{CH_3}")
                bond((px, y), (px, y + q * 0.95), a=0.26, b=0.26)
        if i < 7:
            bond((px, y), (px + dx, y), a=0.24, b=0.27)
    c.segment((x0 - 0.65, y), (x0 - 0.24, y), width=1.1)
    c.segment((x0 + 7 * dx + 0.27, y), (x0 + 7 * dx + 0.68, y), width=1.1)
    for q in (-1, 1):
        for d in (0, 1, 2):
            c.circle((x0 + 3.5 * dx + q * (3.5 * dx + 0.78 + 0.13 * d), y), 0.03, fill="ink", color=None)
    c.text((x0 + 3.5 * dx, 0.35), "a piece of a silicone", pos="center", gap=0, size="footnotesize")


@figure("i1-08-check-which-is-a-gas", size=(NINE, 1.35), kind="drawing",
        alt="A table of four invented elements with the prices of the double and the single bond to oxygen in kJ/mol. "
            "A: 700 and 300. B: 450 and 400. C: 600 and 290. D: 520 and 350. Under it: each price may be wrong by 10.")
def check_gas(c):
    rows = [[r"700", r"450", r"600", r"520"], [r"300", r"400", r"290", r"350"]]
    for (m, s), best in (((700, 300), "molecule"), ((450, 400), "frame"), ((520, 350), "frame")):
        assert abs(2 * m - 4 * s) > 60 and (2 * m > 4 * s) == (best == "molecule")
    assert abs(2 * 600 - 4 * 290) < 60
    table.Table(c, rows, at=(0, 0), head=[r"\mathrm{A}", r"\mathrm{B}", r"\mathrm{C}", r"\mathrm{D}"],
                    left=[r"\ce{E=O}", r"\ce{E-O}"], widths=[1.8] * 4)
    c.text((0, -1.35), "each price may be wrong by 10", pos="right", gap=0, size="footnotesize")
