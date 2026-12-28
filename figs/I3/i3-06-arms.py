"""I3, Chapter 6, Section 4: two arms on one metal. fig:tol-bite, fig:tol-bite-shape, and the figures of three problems."""

import math

from _i3 import CHLORINE, EDGE, GIFT, OTHER, PHOSPHINE, SHORE, bold, page, say
from _i3_complex import Mol, draw, laid
from _i3_phosphines import CONE, name, record
from chb.figlib import FULL, figure, tint

COLOURS = "real"


def near(mol, k):
    return [j if i == k else i for i, j in mol.bonds if k in (i, j)]


def bridge(mol, a, b):
    """The atoms on the shortest way from a to b that does not touch the metal."""
    ways = [[a]]
    while ways:
        w = ways.pop(0)
        for j in near(mol, w[-1]):
            if j == b:
                return w[1:]
            if j and j not in w:
                ways.append([*w, j])
    raise ValueError("no bridge")


def core(number):
    """The metal, the two phosphorus atoms, the halides, the bridge, and of each ring only the first carbon atom (pale)."""
    mol, _ = record(number, hydrogen=False)
    two = [k for k, (kind, _) in enumerate(mol.atoms) if kind == "P"]
    arm = bridge(mol, *two)
    ends = [j for p in two for j in near(mol, p) if j and j not in arm]
    keep = [k for k, (kind, _) in enumerate(mol.atoms) if kind != "C" or k in arm or k in ends]
    new = {k: i for i, k in enumerate(keep)}
    small = Mol([mol.atoms[k] for k in keep], [(new[i], new[j]) for i, j in mol.bonds if i in new and j in new])
    p, q = (mol.atoms[k][1] for k in two)
    out = laid((small.atoms, small.bonds), (0, 0, 0), [b - a for a, b in zip(p, q, strict=True)], [a + b for a, b in zip(p, q, strict=True)])
    return out, [new[k] for k in ends], [new[k] for k in two]


def corner(c, o, a, b, r, words, hue=PHOSPHINE, at=None, **kw):
    c.arc(o, r, a, b, color=hue, width=1.5)
    m = math.radians((a + b) / 2)
    far = at or r + 0.35
    say(c, o[0] + far * math.cos(m), o[1] + far * math.sin(m), words, color=hue, **kw)


@figure("i3-06-two-arms-one-bite", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Three palladium complexes from crystals. Two phosphorus atoms that are joined by one, two and three carbon atoms hold the metal. The angle at the metal is 73.6, 88.3 "
            "and 90.8 degrees.")
def bites(c):
    page(c, FULL, 2.6)
    for x, number, short, n, bite in ((2.35, 2220887, "dppm", 1, 73.6), (6.75, 2003369, "dppe", 2, 88.3), (11.15, 2009005, "dppp", 3, 90.8)):
        mol, pale, two = core(number)
        o = (x, 2.75)
        spot = draw(c, o, mol, 4, -7, 0.62, letters=("Pd", "P", "Cl", "Br"), pale=pale)
        a, b = sorted(math.degrees(math.atan2(spot[k][1] - o[1], spot[k][0] - o[0])) for k in two)
        c.arc(o, 0.72, a, b, color=GIFT, width=1.6)
        say(c, x, 5.95, bold(short))
        say(c, x, 0.8, bold(f"{bite}°"), color=GIFT)
        say(c, x, 0.3, f"{n} carbon between" if n == 1 else f"{n} carbons between", size="footnotesize")


SIDE = 1.35


def spoke(c, o, a, words, long=SIDE, hue=EDGE, kind="flat", face=None):
    m = math.radians(a)
    e = (o[0] + long * math.cos(m), o[1] + long * math.sin(m))
    s = (o[0] + 0.3 * math.cos(m), o[1] + 0.3 * math.sin(m))
    if kind == "front":
        u = (-0.09 * math.sin(m), 0.09 * math.cos(m))
        c.polygon([s, (e[0] + u[0], e[1] + u[1]), (e[0] - u[0], e[1] - u[1])], fill=hue, color=None)
    elif kind == "back":
        c.segment(s, e, color=hue, width=2.2, dash="dotted")
    else:
        c.segment(s, e, color=hue, width=1.8)
    c.circle(e, 0.26, fill=tint(face or SHORE, 0.62), color=face or SHORE, width=1.1)
    if words:
        c.label(e, rf"\mathrm{{{words}}}", pos="center", gap=0, size="scriptsize", tick=True)
    return e


def heart(c, o):
    c.circle(o, 0.3, fill="#CBD5E1", color=EDGE, width=1.1)
    c.label(o, r"\mathrm{M}", pos="center", gap=0, size="scriptsize", tick=True)


def arm(c, p, q, out, hue=PHOSPHINE):
    """The bridge between two phosphorus atoms, drawn as a bow to the outside."""
    m = ((p[0] + q[0]) / 2 + out[0], (p[1] + q[1]) / 2 + out[1])
    c.path([((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1])
            for t in (k / 24 for k in range(2, 23))], color=hue, width=2.4)


@figure("i3-06-bite-and-shape", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four pictures of a metal with two joined phosphorus atoms: in a flat square with 90 degrees, in a tetrahedron with 109.5 degrees, in the middle plane of a "
            "bipyramid with 120 degrees, and from the plane to the top of the bipyramid with 90 degrees.")
def shapes(c):
    page(c, FULL, 2.5)
    y = 3.25
    o = (1.75, y)
    p, q = (spoke(c, o, a, "P", face=PHOSPHINE) for a in (135, 45))
    for a in (225, 315):
        spoke(c, o, a, "")
    heart(c, o)
    arm(c, p, q, (0, 0.95))
    corner(c, o, 45, 135, 0.62, "90°", GIFT, at=0.95)
    o = (5.05, y)
    p, q = (spoke(c, o, a, "P", face=PHOSPHINE) for a in (144.75, 35.25))
    spoke(c, o, 250, "", kind="front")
    spoke(c, o, 300, "", kind="back", long=1.2)
    heart(c, o)
    arm(c, p, q, (0, 1.15))
    corner(c, o, 35.25, 144.75, 0.62, "109.5°", GIFT, at=0.95)
    o = (8.35, y)                                                      # seen from above the plane of three
    p, q = (spoke(c, o, a, "P", face=PHOSPHINE) for a in (150, 30))
    spoke(c, o, 270, "")
    c.circle(o, 0.44, color=SHORE, width=1.6, fill=tint(SHORE, 0.62))
    heart(c, o)
    arm(c, p, q, (0, 1.35))
    corner(c, o, 30, 150, 0.72, "120°", GIFT, at=1.05)
    o = (11.6, y)
    q = spoke(c, o, 90, "P", face=PHOSPHINE)
    p = spoke(c, o, 0, "P", face=PHOSPHINE)
    spoke(c, o, 270, "")
    spoke(c, o, 205, "", kind="front", long=1.1)
    spoke(c, o, 155, "", kind="back", long=1.1)
    heart(c, o)
    arm(c, p, q, (0.75, 0.75))
    corner(c, o, 0, 90, 0.62, "90°", GIFT, at=1.02)
    for x, w, v in ((1.75, "flat square", "4 places"), (5.05, "tetrahedron", "4 places"), (8.35, "bipyramid from above", "two of the middle three"),
                    (11.6, "bipyramid", "one middle, one end")):
        say(c, x, 1.05, bold(w))
        say(c, x, 0.5, v, size="footnotesize")
    say(c, 6.7, 6.0, "The bow is the bridge between the two phosphorus atoms.", color=PHOSPHINE)


@figure("i3-06-problem-two-arms", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two ligands with two phosphorus atoms on a metal. Ligand A has an angle of 72 degrees at the metal, ligand B an angle of 111 degrees.")
def two_arms(c):
    page(c, FULL, 1.95)
    for x, w, bite, out in ((3.6, "A", 72, 0.75), (9.8, "B", 111, 1.2)):
        o = (x, 1.5)
        p, q = (spoke(c, o, a, "P", 1.7, face=PHOSPHINE) for a in (90 + bite / 2, 90 - bite / 2))
        heart(c, o)
        arm(c, p, q, (0, out))
        corner(c, o, 90 - bite / 2, 90 + bite / 2, 0.8, f"{bite}°", GIFT, at=1.15)
        say(c, x, 0.6, bold(w))


@figure("i3-06-problem-how-many-fit", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Slices through three cones, each with its tip on a metal atom. The full angles are 104, 137 and 160 degrees.")
def fit(c):
    page(c, FULL, 2.2)
    for x, p in ((2.3, "PF3"), (6.7, "P(CF3)3"), (11.1, "PiPr3")):
        o = (x, 1.6)
        half = math.radians(CONE[p] / 2)
        rim = [(o[0] + 1.95 * math.sin(half * k / 20), o[1] + 1.95 * math.cos(half * k / 20)) for k in range(-20, 21)]
        c.polygon([o, *rim], fill=tint(PHOSPHINE, 0.85), color=PHOSPHINE, width=1.2)
        c.arc(o, 0.75, 90 - CONE[p] / 2, 90 + CONE[p] / 2, color=GIFT, width=1.5)
        say(c, x, o[1] + 1.1, f"{CONE[p]:.0f}°", color=GIFT)
        heart(c, o)
        say(c, x, 0.55, name(p))


LOSS = (("PF3", 104, 104.7, 73), ("PMe3", 118, 122.1, 61), ("PMe2Ph", 122, 133.2, 54), ("P(OEt)3", 109, 152.6, 44), ("P(OMe)3", 107, 153.0, 43), ("PPh3", 145, 152.0, 42))
MORE = {"PMe2Ph": r"$\mathrm{PMe_2Ph}$", "P(OEt)3": r"$\mathrm{P(OEt)_3}$"}


def field(c, x0, title, column, notes):
    x, y = lambda a: x0 + 0.95 + (a - 100) * 4.6 / 60, lambda e: 1.25 + (e - 35) * 3.4 / 45
    c.arrow((x(100), y(35)), (x(163), y(35)), color="ink", width=1.0)
    c.arrow((x(100), y(35)), (x(100), y(82)), color="ink", width=1.0)
    for a in range(100, 161, 20):
        c.segment((x(a), y(35)), (x(a), y(80)), color="light", width=0.5)
        say(c, x(a), y(35) - 0.3, f"{a}°", size="footnotesize")
    for e in range(40, 81, 10):
        c.segment((x(100), y(e)), (x(160), y(e)), color="light", width=0.5)
        say(c, x(100) - 0.12, y(e), str(e), pos="left", size="footnotesize")
    for row in LOSS:
        odd = row[0] in MORE and row[0] != "PMe2Ph" or row[0] == "P(OMe)3"
        c.circle((x(row[column]), y(row[3])), 0.1, fill=OTHER if odd else PHOSPHINE, color="white", width=0.7)
        if row[0] in notes:
            dx, dy, side = notes[row[0]]
            say(c, x(row[column]) + dx, y(row[3]) + dy, MORE.get(row[0]) or name(row[0]), pos=side, size="footnotesize")
    say(c, x0 + 3.3, 5.5, bold(title))


@figure("i3-06-problem-loss-of-a-phosphine", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Two plots of the heat that it takes to pull six phosphines off titanium. Against Tolman's cone angle the two phosphites with 107 and 109 degrees lie far below the "
            "others. Against a computed angle all six lie on one falling line.")
def loss(c):
    page(c, FULL, 2.4)
    right = (0.16, 0.05, "right")
    field(c, 0.0, "against Tolman's angle", 1, {"PF3": right, "PMe3": right, "PMe2Ph": right, "P(OEt)3": (0.18, 0.12, "right"), "P(OMe)3": (0.1, -0.32, "right"),
                                                "PPh3": (0.0, 0.32, "center")})
    field(c, 6.9, "against a computed angle", 2, {"PF3": right, "PMe3": right, "PMe2Ph": right, "P(OEt)3": (0.0, 0.36, "center"), "PPh3": (-0.14, -0.05, "left")})
    say(c, 0.1, 6.0 - 0.02, "kJ/mol", pos="right", size="footnotesize")
    say(c, 6.7, 0.35, "The heat to pull the phosphine off. The two phosphites are red.", size="footnotesize")
