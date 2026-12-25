"""E2, Chapter 10: the molecules. Mercury in four forms, three samples to tell apart, methylmercury on the sulfur of cysteine, the three
views of it, and arsenate beside phosphate."""

from _e2_10 import (
    AIR,
    BACK,
    FILL,
    FINE,
    FULL,
    INK,
    LIFE,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    atom,
    bond,
    card,
    figure,
    fish,
    math,
    np,
    page,
    sign,
    tint,
    words,
)
from chb import molecule
from chb.figlib import models

COLOURS = "real"

# The record of methylmercury on cysteine. It stands here and not in structures/, because the check of that folder counts valence electrons
# and has none for mercury. The places are calculated: the conformer of cysteine of structures/cysteine.yaml (ETKDGv3 and MMFF94), with
# the hydrogen on sulfur replaced by mercury and a methyl group in one line. C-Hg 2.10 and Hg-S 2.35 angstroms are rounded from the
# crystals of George and colleagues 2010, and the angle at sulfur, 104 degrees, is set by hand.
PLACES = (
    (-0.408, 1.639, 0.164), (-0.229, 0.251, -0.349), (-1.24, -0.724, 0.27), (-2.964, -0.252, -0.091), (-4.243, -1.911, 0.974),
    (-5.385, -3.394, 1.927), (1.192, -0.251, -0.066), (1.551, -1.412, 0.037), (2.099, 0.749, 0.035), (-0.269, 1.634, 1.176),
    (0.378, 2.19, -0.194), (-0.342, 0.274, -1.44), (-1.118, -0.764, 1.359), (-1.085, -1.74, -0.108), (-6.445, -3.195, 1.766),
    (-5.132, -4.37, 1.513), (-5.173, -3.386, 2.996), (2.95, 0.283, 0.18),
)


def level():
    """Methylmercury on cysteine and the places of its atoms, with the long axis of the molecule level and the methyl group on the left."""
    mol = molecule.molecule({"smiles": "NC(CS[Hg]C)C(=O)O", "space": {"xyz": [list(p) for p in PLACES]}})
    x = np.array(PLACES, float)
    y = x - x.mean(axis=0)
    v = np.linalg.eigh(y.T @ y)[1]
    r = np.stack([v[:, 2], v[:, 1], v[:, 0]])
    if (y @ r[0])[5] > 0:
        r[0] *= -1
    if np.linalg.det(r) < 0:
        r[2] *= -1
    z = y @ r.T
    return mol, z - (z.max(axis=0) + z.min(axis=0)) / 2


def lattice(c, x0, y0, nx, ny, step, r):
    """A piece of a solid of mercury and sulfur: each atom stands between atoms of the other kind."""
    for i in range(nx):
        for j in range(ny):
            p = (x0 + i * step, y0 + j * step)
            if i + 1 < nx:
                bond(c, p, (p[0] + step, p[1]), 1.6)
            if j + 1 < ny:
                bond(c, p, (p[0], p[1] + step), 1.6)
    for i in range(nx):
        for j in range(ny):
            hg = (i + j) % 2 == 0
            atom(c, x0 + i * step, y0 + j * step, "Hg" if hg else "S", r if hg else 0.85 * r)


def methyl(c, x, y, r=0.3, long=0.8, on=None, turn=0.0):
    """A carbon atom with its hydrogen atoms beside a mercury atom at (x, y). on is the symbol of the partner on the other side."""
    u = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
    a = (x - long * u[0], y - long * u[1])
    bond(c, a, (x, y))
    for s in (-1, 0, 1):
        t = math.radians(turn + 180 + 62 * s)
        h = (a[0] + 0.62 * long * math.cos(t), a[1] + 0.62 * long * math.sin(t))
        bond(c, a, h, 1.4)
        atom(c, *h, "H", 0.5 * r, "none")
    atom(c, *a, "C", 0.9 * r)
    if on:
        b = (x + long * u[0], y + long * u[1])
        bond(c, (x, y), b)
        atom(c, *b, on, 0.95 * r)
    atom(c, x, y, "Hg", 1.05 * r)


@figure("e2-10-one-metal-four-forms", size=(FULL, 3.1), kind="drawing",
        alt="Four panels. Mercury sulfide: mercury and sulfur atoms in a lattice, it stays in stone. The metal: single mercury atoms as a vapour, it travels with the wind. The ion with two charges and two chlorine atoms, it travels with rain and rivers. Methylmercury on sulfur, a fish below it, it travels with the food.")
def four(c):
    page(c, FULL, 3.1)
    w = 3.2
    forms = ((r"$\mathrm{HgS}$", "a red stone", "soil", SOIL, ("stays in the hill",)), (r"$\mathrm{Hg}$", "the metal, a vapour", "air", AIR, ("goes with the wind",)),
             (r"$\mathrm{Hg^{2+}}$", "an ion", "water", WATER, ("goes with the rain", "and settles in mud")), (r"$\mathrm{CH_3Hg^+}$", "with a carbon atom", "life", LIFE, ("goes with the food",)))
    for k, (tex, name, what, color, way) in enumerate(forms):
        x0 = 0.18 + 3.32 * k
        m = x0 + w / 2
        card(c, x0, 0.15, x0 + w, 7.1, color=color)
        words(c, m, 6.65, tex)
        words(c, m, 6.15, name, size=FINE)
        c.polygon([(x0 + 0.1, 2.35), (x0 + w - 0.1, 2.35), (x0 + w - 0.1, 5.7), (x0 + 0.1, 5.7)], color=None, fill=(tint(SOIL, 0.85), SKY, WET, tint(LIFE, 0.88))[k], layer=FILL)
        sign(c, what, m, 1.75, 0.32)
        for j, line in enumerate(way):
            words(c, m, 1.0 - 0.42 * j, line, size=FINE)
        if k == 0:
            lattice(c, m - 1.05, 3.0, 4, 4, 0.7, 0.29)
        elif k == 1:
            for p in ((m - 0.95, 3.2), (m + 0.85, 3.05), (m - 0.05, 4.05), (m - 0.9, 5.1), (m + 0.95, 5.0)):
                atom(c, *p, "Hg", 0.29)
        elif k == 2:
            for a, b, t in ((m, 4.75, 12), (m, 3.35, -14)):
                d = (0.78 * math.cos(math.radians(t)), 0.78 * math.sin(math.radians(t)))
                for s in (-1, 1):
                    bond(c, (a, b), (a + s * d[0], b + s * d[1]))
                    atom(c, a + s * d[0], b + s * d[1], "Cl", 0.29)
                atom(c, a, b, "Hg", 0.31)
        else:
            methyl(c, m + 0.1, 4.6, 0.29, 0.82, "S", 8)
            fish(c, m - 0.2, 3.1, 0.62)


@figure("e2-10-check-form", size=(FULL, 2.4), kind="particles",
        alt="Three samples. A: six mercury atoms in a lattice, with sulfur atoms on all sides. B: six mercury atoms, each with a carbon atom on one side and a sulfur atom on the other, on a wavy band. C: six single mercury atoms, far apart.")
def check(c):
    page(c, FULL, 2.4)
    for k, name in enumerate("ABC"):
        x0 = 0.18 + 4.42 * k
        m = x0 + 2.13
        card(c, x0, 0.15, x0 + 4.26, 5.4, fill=(tint(SOIL, 0.88), tint(LIFE, 0.9), SKY)[k])
        words(c, m, 5.75, name)
        if k == 0:
            lattice(c, m - 1.35, 1.9, 4, 3, 0.9, 0.31)
        elif k == 1:
            for i, y in enumerate((4.35, 2.8, 1.2)):
                t = np.linspace(-1.95, 1.95, 60)
                c.path([(m + u, y + 0.1 * math.sin(4.2 * u + i)) for u in t], color=tint(LIFE, 0.35), width=4.0, layer=BACK)
                for s in (-1, 1):
                    a = m + 1.0 * s + 0.12
                    b = y + 0.1 * math.sin(4.2 * (a - m) + i)
                    for q, sym, r in (((a - 0.62, b), "C", 0.26), ((a + 0.62, b), "S", 0.27)):
                        bond(c, (a, b), q, 1.8)
                        atom(c, *q, sym, r)
                    atom(c, a, b, "Hg", 0.3)
        else:
            for p in ((m - 1.45, 1.0), (m + 0.35, 1.35), (m + 1.5, 2.6), (m - 0.75, 2.75), (m + 0.5, 4.3), (m - 1.4, 4.5)):
                atom(c, *p, "Hg", 0.31)


@figure("e2-10-methylmercury-model", size=(FULL, 2.6), kind="molecule-3d",
        alt="A ball and stick model of a long molecule. From the left: a carbon atom with three hydrogen atoms, a large mercury atom, a yellow sulfur atom, all nearly in one line, then the rest of cysteine with a nitrogen atom and two oxygen atoms. 210 pm from carbon to mercury and 235 pm from mercury to sulfur.")
def model(c):
    page(c, FULL, 2.6)
    mol, xyz = level()
    s, at, turn, tilt = 1.12, (6.73, 3.95), 20, -40
    models.molecule(c, mol, turn=turn, tilt=tilt, scale=s, at=at, xyz=xyz)

    def spot(i):
        q = models.view(xyz[i], turn, tilt)
        f = models.EYE / (models.EYE - q[2])
        return at[0] + s * f * q[0], at[1] + s * f * q[1]
    cm, hg, sulfur = spot(5), spot(4), spot(3)
    d = np.array(sulfur) - np.array(cm)
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    n = n if n[1] > 0 else -n
    for p, q, name in ((cm, hg, "210 pm"), (hg, sulfur, "235 pm")):
        m = (np.array(p) + np.array(q)) / 2 + 0.62 * n
        words(c, *m, name, size=FINE)
    y = 0.95
    words(c, cm[0], y, "methyl group")
    words(c, hg[0], y, "mercury", STUFF)
    words(c, sulfur[0], y, "sulfur")
    words(c, 9.7, y, "the rest of cysteine")
    words(c, 9.7, 0.45, "in a protein more of the chain follows here", size=FINE)


@figure("e2-10-three-views-methylmercury", size=(FULL, 2.4), kind="three-views",
        alt="Three panels. What you see: a piece of fish on a plate. What the particles do: a long chain of a protein with a sulfur atom on it, and on the sulfur a mercury atom with a methyl group. What the symbols say: CH3, Hg, S and protein joined by lines.")
def three(c):
    page(c, FULL, 2.4)
    for k, name in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.15, x0 + 4.3, 5.3)
        words(c, x0 + 2.15, 5.7, name)
    t = np.linspace(0, 2 * math.pi, 90)
    for r, fill in ((1.0, "#E5E7EB"), (0.78, "#F9FAFB")):
        c.polygon([(2.3 + 1.95 * r * math.cos(a), 2.6 + 1.15 * r * math.sin(a)) for a in t], color=INK, fill=fill, width=0.9)
    c.polygon([(2.3 + 1.12 * math.cos(a) * (1 + 0.1 * math.cos(2 * a)), 2.75 + 0.5 * math.sin(a) * (1 + 0.12 * math.sin(3 * a))) for a in t], color="#9F5340", fill="#E8A48C", width=1.0)
    for u in (-0.7, -0.35, 0.0, 0.35, 0.7):
        v = np.linspace(-0.3, 0.3, 12)
        c.path([(2.3 + u + 0.12 * math.cos(5 * a), 2.75 + a) for a in v], color="#C77B63", width=0.8)
    words(c, 2.3, 0.7, "a piece of fish")
    u = np.linspace(4.7, 8.7, 120)
    c.path([(a, 1.55 + 0.35 * math.sin(3.1 * a)) for a in u], color=tint(LIFE, 0.3), width=7.0)
    sx = 6.75
    sy = 1.55 + 0.35 * math.sin(3.1 * sx)
    c.segment((sx, sy), (sx + 0.1, 2.55), color=INK, width=2.0)
    methyl(c, 6.4, 3.35, 0.36, 0.95, "S", -58)
    words(c, 5.6, 0.7, "a protein", LIFE)
    words(c, 11.14, 3.4, r"$\mathrm{CH_3{-}Hg{-}S{-}}$protein")
    words(c, 11.14, 2.2, "mercury holds on to", size=FINE)
    words(c, 11.14, 1.76, "sulfur, not to fat", size=FINE)


@figure("e2-10-arsenate-and-phosphate", size=(FULL, 2.5), kind="molecule-3d",
        alt="Two tetrahedra side by side, drawn to one scale. Left phosphate: a phosphorus atom between four oxygen atoms. Right arsenate: an arsenic atom between four oxygen atoms, a little larger. Both have three negative charges.")
def pair(c):
    page(c, FULL, 2.5)
    k = 1 / math.sqrt(3)
    for x, symbol, d, name, tex in ((3.4, "P", 1.54, "phosphate", r"$\mathrm{PO_4^{3-}}$"), (10.0, "As", 1.69, "arsenate", r"$\mathrm{AsO_4^{3-}}$")):
        s, y = 1.05, 3.45
        parts = [(0.0, (x, y), symbol, 0.42)]
        a, b = math.radians(28), math.radians(-14)
        for q in ((k, k, k), (-k, -k, k), (-k, k, -k), (k, -k, -k)):
            u, v, w = (d * i for i in q)
            u, w = u * math.cos(a) + w * math.sin(a), w * math.cos(a) - u * math.sin(a)
            v, w = v * math.cos(b) - w * math.sin(b), v * math.sin(b) + w * math.cos(b)
            parts.append((w, (x + s * u, y + s * v), "O", 0.36))
        for z, p, sym, r in sorted(parts, key=lambda t: t[0]):
            if sym == "O" and z < 0:
                bond(c, (x, y), p, 2.4)
        for z, p, sym, r in sorted(parts, key=lambda t: t[0]):
            if sym != "O":
                for zz, pp, ss, _ in parts:
                    if ss == "O" and zz >= 0:
                        c.segment((x, y), pp, color="#6B7280", width=2.6)
            atom(c, *p, sym, r)
        words(c, x, 0.95, f"{name}, {tex}")
        if symbol == "As":
            words(c, x, 0.45, "its bonds are about a tenth longer", size=FINE)
