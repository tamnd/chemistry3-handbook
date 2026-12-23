"""I1, Chapter 8, Section 3: tetrahedra of silicon and oxygen that share corners, and the minerals they build."""

import math
import random

import numpy as np
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el

from _i1_08 import (
    FACE,
    MARK,
    OXYGEN,
    R3,
    box,
    ce,
    chain,
    double,
    model,
    page,
    ring,
    shared,
    sheet,
    tri,
)

COLOURS = "real"   # dark mode of the site keeps them

GREEN = "#A9C7A2"                                    # the ground colour of a layer of magnesium or aluminium


def upright():
    """The four corners of a tetrahedron of the radius 1 with one corner straight up."""
    h = 1 / 3
    r = math.sqrt(1 - h * h)
    return [np.array([0, 1, 0])] + [np.array([r * math.cos(math.radians(a)), -h, r * math.sin(math.radians(a))]) for a in (90, 210, 330)]


def flat(c, tris, at, s, dots=None, corners=0.0, fill=FACE, colours=None, width=0.9):
    """A pattern of tetrahedra from above: its middle goes to `at`, and s is the side of one triangle in cm."""
    r = 1 / R3
    pts = [(m[0] + r * math.cos(math.radians(a + t)), m[1] + r * math.sin(math.radians(a + t))) for m, a in tris for t in (0, 120, 240)]
    x = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
    y = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    for i, (m, a) in enumerate(tris):
        tri(c, (at[0] + s * (m[0] - x), at[1] + s * (m[1] - y)), a, s, dots=dots or 0.09 * s + 0.02, corners=corners,
            fill=(colours or {}).get(i, fill), width=width)


def side(c, x, y, s, up=True, fill=FACE):
    """One tetrahedron from the side: a triangle that stands on its ground (up) or hangs from it."""
    h = s * 0.8 * (1 if up else -1)
    c.polygon([(x - s / 2, y), (x + s / 2, y), (x, y + h)], fill=fill, width=0.8)


def ion(c, p, s, r=0.17):
    el.atom(c, p, s, r=r, show="none")


# the nine minerals: name, formula, hardness, silicon (with aluminium in tetrahedra), their oxygen, shared corners, pattern
NINE = (
    ("forsterite", ce("Mg2SiO4"), "7", 1, 4, 0, [((0, 0), 90)]),
    ("thortveitite", ce("Sc2Si2O7"), "6 to 7", 2, 7, 1, [((-0.5, 0), 180), ((0.5, 0), 0)]),
    ("beryl", ce("Be3Al2Si6O18"), "7.5 to 8", 6, 18, 2, ring(6)),
    ("wollastonite", ce("CaSiO3"), "4.5 to 5", 1, 3, 2, chain(5)),
    ("tremolite", ce("Ca2Mg5Si8O22(OH)2"), "5 to 6", 8, 22, 2.5, double(4)),
    ("talc", ce("Mg3Si4O10(OH)2"), "1", 4, 10, 3, sheet(4, 3)),
    ("muscovite", ce("KAl2(Si3Al)O10(OH)2"), "2.5", 4, 10, 3, sheet(4, 3)),
    ("albite", ce("NaAlSi3O8"), "6 to 6.5", 4, 8, 4, None),
    ("quartz", ce("SiO2"), "7", 1, 2, 4, None),
)
assert all(abs(o / si - (4 - s / 2)) < 1e-9 for _, _, _, si, o, s, _ in NINE)
_r = 1 / R3
NINE[1][6][0] = ((-_r, 0), 0)          # a pair: two triangles that meet at the point (0, 0)
NINE[1][6][1] = ((_r, 0), 180)
assert shared(NINE[1][6]) == [1, 1]


def frame(c, at, s, al=()):
    """A piece of a frame drawn flat: four rings of four, each tetrahedron shares corners in the plane and up or down."""
    k = 0
    for i in range(3):
        for j in range(3):
            p = (at[0] + (i - 1) * s, at[1] + (j - 1) * s)
            q = 0.5 * s
            turn = 14 if (i + j) % 2 else -14
            pts = [(p[0] + q * math.cos(math.radians(turn + a)), p[1] + q * math.sin(math.radians(turn + a))) for a in (0, 90, 180, 270)]
            c.polygon(pts, fill=tint("#7C8FA6", 0.35) if k in al else FACE, width=0.8)
            c.segment(pts[0], pts[2], width=0.5, color="#6B7280")
            c.segment(pts[1], pts[3], width=0.5, color="#6B7280")
            k += 1


@figure("i1-08-one-tetrahedron", size=(FULL, 2.0), kind="drawing",
        alt="Three drawings of one group SiO4. First, balls: a pale silicon in the middle with sticks to four red oxygen atoms. "
            "Second, a solid body with four faces and the oxygen atoms at its corners. Third, from above: a triangle with a red dot in "
            "its middle and three red dots at its corners.")
def one_tetrahedron(c):
    page(c, FULL, 2.0)
    r = 1.45
    corners = upright()
    turn, tilt = 22, 12
    atoms = [(np.zeros(3), "Si", 0.36)] + [(p * r, "O", 0.24) for p in corners]
    model(c, (2.2, 2.75), 1.0, atoms, [(0, i) for i in range(1, 5)], turn=turn, tilt=tilt, stick=3.0)
    from _i1_08 import seen

    at = np.array((6.7, 2.75))
    q = [at + r * seen(p, turn, tilt)[:2] for p in corners]
    depth = [seen(p, turn, tilt)[2] for p in corners]
    back = min(range(1, 4), key=lambda i: depth[i])
    others = sorted((i for i in range(1, 4) if i != back), key=lambda i: q[i][0])
    left, right = others
    for a, b in ((left, right),):
        c.polygon([q[0], q[a], q[b]], fill=FACE, width=1.0)
    for a in (left, right):
        lo = [q[0], q[a], q[back]]
        # a side face can be seen when it turns to the reader
        pa, pb, pc = (corners[k] for k in (0, a, back))
        n = np.cross(pb - pa, pc - pa)
        n = n if np.dot(n, pa + pb + pc) > 0 else -n
        if seen(n, turn, tilt)[2] > 0:
            c.polygon(lo, fill=tint("#B08D2E", 0.45), width=1.0)
        else:
            c.segment(q[a], q[back], dash="dashed", width=0.7, color="muted")
    if all(seen(np.cross(corners[a] - corners[0], corners[back] - corners[0]), turn, tilt)[2] != 0 for a in (left, right)):
        c.segment(q[0], q[back], dash="dashed", width=0.7, color="muted")
    for p in q:
        c.circle(p, 0.13, fill=OXYGEN, width=0.5)
    tri(c, (11.2, 2.5), 90, 2.5, corners=0.13, dots=0.13, width=1.2)
    for x, words in ((2.2, "balls"), (6.7, "a solid"), (11.2, "from above")):
        c.text((x, 0.3), words, pos="center", gap=0, size="footnotesize")
    c.label((4.05, 4.6), ce("SiO4^4-"), pos="center", gap=0)


@figure("i1-08-silicate-counter", size=(FULL, 3.55), kind="crystal",
        alt="Nine fields, each with a pattern of triangles from above, a mineral, its formula, oxygen for each silicon and the hardness. "
            "Forsterite: an island, 4, 7. Thortveitite: a pair, 3.5, 6 to 7. Beryl: a ring of six, 3, 7.5 to 8. Wollastonite: a chain, "
            "3, 4.5 to 5. Tremolite: a double chain, 2.75, 5 to 6. Talc: a sheet, 2.5, 1. Muscovite: a sheet with aluminium in "
            "one of four places, 2.5, 2.5. Albite: a frame with aluminium, 2, 6 to 6.5. Quartz: a frame, 2, 7.")
def counter(c):
    page(c, FULL, 3.55)
    w, h = 13.46 / 3, 9.0 / 3
    kinds = ("island", "pair", "ring", "chain", "double chain", "sheet", "sheet", "frame", "frame")
    size = (0.95, 0.78, 0.5, 0.38, 0.46, 0.44, 0.44, 0.42, 0.42)
    for n, (name, formula, hard, si, o, _, tris) in enumerate(NINE):
        x, y = w * (n % 3), 9.0 - h * (n // 3 + 1)
        box(c, x + 0.05, y + 0.05, x + w - 0.05, y + h - 0.05, fill="#FBFBFA")
        at = (x + 1.15, y + 1.32)
        gray = tint("#7C8FA6", 0.35)
        if tris is None:
            frame(c, at, size[n], al=(1, 6) if n == 7 else ())
        else:
            flat(c, tris, at, size[n], colours={1: gray, 6: gray, 11: gray} if n == 6 else None, width=0.7)
        c.label((x + 0.2, y + h - 0.36), formula, pos="right", gap=0, size="footnotesize")
        xr = x + 2.3
        c.text((xr, y + 1.95), name, pos="right", gap=0, size="footnotesize")
        c.text((xr, y + 1.5), kinds[n], pos="right", gap=0, size="footnotesize", color=MARK)
        c.label((xr, y + 0.95), rf"\mathrm{{O:Si}}\ {o / si:g}", pos="right", gap=0, size="footnotesize")
        c.label((xr, y + 0.45), rf"\text{{hard }}\ \text{{{hard}}}", pos="right", gap=0, size="footnotesize")


@figure("i1-08-chain-and-asbestos", size=(FULL, 2.3), kind="crystal",
        alt="Left above, a single chain of tetrahedra from above, each with two shared corners. Left below, a double chain: two chains "
            "that also share corners across; a broken frame marks four tetrahedra, Si4O11. Right, a bundle of "
            "thin parallel fibres, some of them splitting off at the end.")
def threads(c):
    page(c, FULL, 2.3)
    s = 0.92
    flat(c, chain(8), (3.85, 4.75), s, corners=0.06)
    flat(c, double(8), (3.85, 2.4), s, corners=0.06)
    # the piece that repeats is two triangles long
    x = 3.85 - 0.0 * s
    c.path([(x - s, 1.02), (x + s, 1.02), (x + s, 3.78), (x - s, 3.78), (x - s, 1.02)], dash="dashed", color="#BE123C", width=1.4)
    c.label((x + s, 0.95), ce("Si4O11"), pos="below left", gap=3, size="footnotesize", color="#BE123C")
    c.text((0.2, 5.5), "single chain", pos="right", gap=0, size="footnotesize")
    c.text((0.2, 0.55), "double chain", pos="right", gap=0, size="footnotesize")
    rng = random.Random(9)
    for i in range(26):
        t = (i - 12.5) / 12.5
        y0 = 3.05 + 0.75 * t + rng.uniform(-0.02, 0.02)
        spread = rng.uniform(0.25, 1.5) * t + rng.uniform(-0.25, 0.25)
        end = rng.uniform(0, 0.9)
        pts = [(8.4 + (4.8 - end) * u, y0 + spread * max(0, u - 0.45) ** 1.8) for u in np.linspace(0, 1, 30)]
        c.path(pts, color=rng.choice(("#5F7D8C", "#8FA9B5", "#A9BCC4", "#74909D")), width=rng.uniform(1.0, 2.0))
    c.text((10.8, 0.55), "a bundle of fibres", pos="center", gap=0, size="footnotesize")


def package(c, x, y, n, s, both=True, al=False):
    """A package from the side: tetrahedra, a layer of metal ions with OH, and for `both` tetrahedra again. Gives its height."""
    h, m = 0.8 * s, 0.42
    for i in range(n):
        side(c, x + (i + 0.5) * s, y, s, True, fill=tint("#7C8FA6", 0.35) if al and i % 4 == 1 else FACE)
    c.polygon([(x, y + h), (x + n * s, y + h), (x + n * s, y + h + m), (x, y + h + m)], fill=GREEN, width=0.8)
    for i in range(n):
        ion(c, (x + (i + 0.5) * s, y + h + m / 2), "Mg" if not al and both else "Al", r=0.1)
    if both:
        for i in range(n):
            side(c, x + (i + 0.5) * s, y + 2 * h + m, s, False, fill=tint("#7C8FA6", 0.35) if al and i % 4 == 3 else FACE)
        return 2 * h + m
    for i in range(n):
        p = (x + (i + 0.5) * s, y + h + m + 0.14)
        c.circle(p, 0.09, fill=OXYGEN, width=0.4)
        c.circle((p[0] + 0.1, p[1] + 0.09), 0.055, fill="white", width=0.4)
    return h + m + 0.25


@figure("i1-08-sheet-and-clay", size=(FULL, 2.9), kind="crystal",
        alt="Three stacks from the side. Talc: packages of two rows of triangles with a green layer of magnesium between them, and empty "
            "gaps between the packages. Mica: the same packages with aluminium in some triangles, and potassium ions in every "
            "gap. Kaolinite: packages of one row of triangles and one green layer, with OH groups on the upper face.")
def sheets(c):
    page(c, FULL, 2.9)
    s, n = 0.47, 8
    for x, name in ((0.2, "talc"), (4.85, "mica"), (9.5, "kaolinite")):
        c.text((x + n * s / 2, 0.3), name, pos="center", gap=0, size="footnotesize")
    y = 0.85
    for _ in range(4):
        y += package(c, 0.2, y, n, s) + 0.42
    y = 0.85
    for i in range(4):
        y += package(c, 4.85, y, n, s, al=True)
        if i < 3:
            for j in range(n // 2):
                ion(c, (4.85 + (2 * j + 1) * s, y + 0.21), "K", r=0.17)
        y += 0.42
    y = 0.85
    for _ in range(5):
        y += package(c, 9.5, y, n, s, both=False) + 0.12


@figure("i1-08-frame-and-zeolite", size=(FULL, 2.5), kind="crystal",
        alt="Two frames drawn flat, each with pale and grey centres that share red oxygen atoms. Left, small rings that leave no room. Right, "
            "a wide ring of twelve centres with a large room inside; two ions and three molecules of water sit in it, and arrows show "
            "that they can go in and out.")
def rooms(c):
    page(c, FULL, 2.5)

    def net(points, bonds, gray, r=0.17):
        for i, j in bonds:
            c.segment(points[i], points[j], color="#6B7280", width=1.3)
        for i, j in bonds:
            c.circle(((points[i][0] + points[j][0]) / 2, (points[i][1] + points[j][1]) / 2), 0.095, fill=OXYGEN, width=0.4)
        for i, p in enumerate(points):
            c.circle(p, r, fill=tint("#7C8FA6", 0.25) if i in gray else el.colour("Si"), width=0.6)

    s = 0.92
    pts = [(0.9 + s * i + (0.1 if j % 2 else -0.1), 1.05 + s * j + (0.1 if i % 2 else -0.1)) for j in range(6) for i in range(6)]
    bonds = [(k, k + 1) for k in range(36) if k % 6 < 5] + [(k, k + 6) for k in range(30)]
    net(pts, bonds, {1, 9, 17, 18, 26, 34, 28, 6})
    x, y = 10.0, 3.35
    inner = [(x + 1.75 * math.cos(math.radians(30 * i + 15)), y + 1.75 * math.sin(math.radians(30 * i + 15))) for i in range(12)]
    outer = [(x + 2.6 * math.cos(math.radians(30 * i + 15)), y + 2.6 * math.sin(math.radians(30 * i + 15))) for i in range(12)]
    bonds = [(i, (i + 1) % 12) for i in range(12)] + [(i, i + 12) for i in range(12)] + [(12 + i, 12 + (i + 1) % 12) for i in range(0, 12, 2)]
    net(inner + outer, bonds, {0, 3, 6, 9, 13, 16, 19, 22})
    for p in ((x - 0.55, y + 0.55), (x + 0.5, y - 0.65)):
        ion(c, p, "Na", r=0.25)
    rng = random.Random(2)
    for p in ((x + 0.55, y + 0.5), (x - 0.65, y - 0.5), (x + 0.02, y + 0.0)):
        a = rng.uniform(0, 360)
        for d in (a - 52, a + 52):
            c.circle((p[0] + 0.17 * math.cos(math.radians(d)), p[1] + 0.17 * math.sin(math.radians(d))), 0.09, fill="white", width=0.4)
        c.circle(p, 0.15, fill=OXYGEN, width=0.4)
    c.text((3.2, 0.3), "a dense frame", pos="center", gap=0, size="footnotesize")
    c.text((x, 0.3), "a frame with a room", pos="center", gap=0, size="footnotesize")


@figure("i1-08-check-read-formula", size=(0.9 * FULL, 1.15), kind="drawing",
        alt="Four minerals with their formulas: zircon ZrSiO4, enstatite MgSiO3, kaolinite Al2Si2O5(OH)4, analcime NaAlSi2O6 with one H2O.")
def read_formula(c):
    page(c, 0.9 * FULL, 1.15)
    for i, (name, tex) in enumerate((("zircon", ce("ZrSiO4")), ("enstatite", ce("MgSiO3")),
                                     ("kaolinite", ce("Al2Si2O5(OH)4")), ("analcime", ce("NaAlSi2O6.H2O")))):
        x = 0.1 + 6.05 * (i % 2)
        y = 1.55 - 1.4 * (i // 2)
        box(c, x, y, x + 5.85, y + 1.2)
        c.text((x + 0.3, y + 0.6), name, pos="right", gap=0)
        c.label((x + 5.55, y + 0.6), tex, pos="left", gap=0)
