"""Shared by the figures of P1, Chapter 12: the sum and the difference of two 1s waves, the magnet, and the level diagram.

The waves are those of the hydrogen atom, exp(-r) with r in Bohr radii. The energies of the ion H2+ come from the sum and the
difference of two such waves and from nothing else, which is the simplest calculation that there is. Its known results are
checked here: the floor at 2.49 Bohr radii with a depth of 1.76 eV.
"""

import math

import numpy as np

from chb.figlib import boxes, tint

BOHR = 52.917721                     # pm
HARTREE = 27.211386                  # eV
MARK = "#0F6868"                     # a line or a word that is not a thing
DOWN, UP = "#0F6868", "#B3471B"      # the lower (bonding) and the upper (antibonding) level
IRON, OXYGEN, NITROGEN = "#5B6470", "#9CCBEA", "#D5DADF"


def overlap(d):
    """The overlap of two 1s waves whose nuclei are d pm apart."""
    r = d / BOHR
    return math.exp(-r) * (1 + r + r * r / 3)


def ion(d, sign=1):
    """The energy of H2+ in eV against H and H+ far apart: +1 for the sum of the two waves, -1 for the difference."""
    r = d / BOHR
    j = 1 / r - math.exp(-2 * r) * (1 + 1 / r)
    k = math.exp(-r) * (1 + r)
    return (1 / r - (j + sign * k) / (1 + sign * overlap(d))) * HARTREE


_floor = min(range(60, 400), key=ion)
assert _floor == 132 and round(ion(_floor), 2) == -1.76
D = 105.8                            # pm, two Bohr radii, close to the measured 105.2 pm of H2+
MIDDLE = 4 / (2 * (1 + overlap(D)))  # the density in the middle against that of two half clouds
assert round(overlap(D), 2) == 0.59 and round(MIDDLE, 2) == 1.26 and round(ion(D), 2) == -1.46
assert round(ion(D, -1), 1) == 9.2

# The rule for the magnet: mu0 NA muB^2 n (n + 2) / (3 k T) in 1e-9 m^3/mol, at 293.15 K, with SI constants.
MU_B, MU_0, N_A, K_B = 9.2740101e-24, 1.25663706e-6, 6.02214076e23, 1.380649e-23


def pull(n, kelvin=293.15):
    """The molar susceptibility of a gas with n single electrons in each molecule, in 1e-9 m^3/mol."""
    return MU_0 * N_A * MU_B ** 2 * n * (n + 2) / (3 * K_B * kelvin) * 1e9


assert [round(pull(n), 1) for n in (1, 2, 3)] == [16.1, 42.9, 80.4]


def wave(x, at):
    """The 1s wave of a nucleus at `at` on the line through the nuclei, both in pm, with the height 1 at the nucleus."""
    return np.exp(-np.abs(np.asarray(x, float) - at) / BOHR)


def dots(d, sign, count, seed=12):
    """Places of the electron for the sum (+1) or the difference (-1), drawn by chance from the square: x along the line
    and y across it, in pm, and the sign of the wave there."""
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < count:
        # a point from one of the two clouds, kept with a chance that turns the two clouds into the square of the sum
        r = rng.gamma(3, BOHR / 2)
        v = rng.normal(size=3)
        x, y, z = r * v / np.linalg.norm(v) + np.array([rng.choice([-d / 2, d / 2]), 0, 0])
        a = math.exp(-math.dist((x, y, z), (-d / 2, 0, 0)) / BOHR)
        b = math.exp(-math.dist((x, y, z), (d / 2, 0, 0)) / BOHR)
        if rng.random() < (a + sign * b) ** 2 / (2 * (a * a + b * b)):
            out.append((x, y, a + sign * b))
    return out


def poles(c, x, y, gap=1.0, height=1.5, length=1.5, names=True):
    """The two poles of a strong magnet with the middle of the gap at (x, y): blocks that get narrower to the gap."""
    for s, name in ((-1, "N"), (1, "S")):
        a, b = x + s * gap / 2, x + s * (gap / 2 + length)
        k = x + s * (gap / 2 + 0.45)
        c.polygon([(a, y - 0.28 * height), (k, y - height / 2), (b, y - height / 2), (b, y + height / 2),
                   (k, y + height / 2), (a, y + 0.28 * height)], fill=tint(IRON, 0.45), color="ink", width=0.8)
        if names:
            c.text((x + s * (gap / 2 + 0.6 * length + 0.1), y), name)


def level(c, x, y, half=0.42, color="ink", arrows="", size=0.5):
    """A level as a line, with the electrons on it."""
    c.segment((x - half, y), (x + half, y), color=color, width=1.6)
    if arrows:
        boxes.spin(c, x, y, arrows, size)


def pair_of_levels(c, x, y, down, up, left="", right="", low="", high="", wide=1.35, half=0.42, names=True, size=0.5):
    """The levels of two equal atoms at the height y, and between them the lower and the higher level of the molecule.
    left, right, low and high are the electrons on each level."""
    for s, e in ((-1, left), (1, right)):
        for q in (y - down, y + up):
            c.segment((x + s * (wide - half), y), (x + s * half, q), color="muted", width=0.6, dash="dashed")
        level(c, x + s * wide, y, half, arrows=e, size=size)
    level(c, x, y - down, half, DOWN, low, size)
    level(c, x, y + up, half, UP, high, size)
    if names:
        c.label((x + half, y + up), r"\sigma^*", pos="right", gap=3, color=UP)
        c.label((x + half, y - down), r"\sigma", pos="right", gap=3, color=DOWN)


# The 2p part of the level diagram of two equal atoms: the name of each level, its height, and how many orbitals it has.
# From oxygen on the sigma level is below the pi levels, and up to nitrogen it is above them.
def ladder(electrons, swap):
    """The levels from low to high as (name, height, orbitals, upper?, arrows), filled one after the other, one electron
    in each orbital of a level before the second."""
    rows = [("pi", -0.95, 2, False), ("sigma", -0.45, 1, False)] if swap else [("sigma", -1.15, 1, False),
                                                                                ("pi", -0.65, 2, False)]
    rows += [("pi*", 0.65, 2, True), ("sigma*", 1.35, 1, True)]
    out = []
    for name, y, k, high in rows:
        n = min(electrons, 2 * k)
        electrons -= n
        first = min(n, k)
        out.append((name, y, k, high, ["ud"[:1 + (i < n - first)] if i < first else "" for i in range(k)]))
    assert electrons == 0
    return out


def order(rows):
    """The bond order and the number of single electrons of a ladder."""
    low = sum(len(a) for r in rows if not r[3] for a in r[4])
    high = sum(len(a) for r in rows if r[3] for a in r[4])
    return (low - high) / 2, sum(len(a) == 1 for r in rows for a in r[4])


assert [order(ladder(n, n < 7)) for n in (2, 4, 6, 8, 10, 12)] == [(1, 2), (2, 0), (3, 0), (2, 2), (1, 0), (0, 0)]
assert order(ladder(5, True))[0] == order(ladder(7, False))[0] == 2.5
SIGN = {"pi": r"\pi", "sigma": r"\sigma", "pi*": r"\pi^*", "sigma*": r"\sigma^*"}


def molecule_levels(c, x, y, rows, half=0.3, gap=0.16, k=1.0, size=0.42, names=True):
    """Draw a ladder with its middle at (x, y); the two orbitals of a pi level stand side by side."""
    for name, h, n, high, arrows in rows:
        col = UP if high else DOWN
        for i in range(n):
            level(c, x + (i - (n - 1) / 2) * (2 * half + gap), y + k * h, half, col, arrows[i], size)
        if names:
            c.label((x + (n * (2 * half + gap) - gap) / 2, y + k * h), SIGN[name], pos="right", gap=3, color=col,
                    size="footnotesize")


# A 2p wave with the exponent of Slater's rule for oxygen, 4.55/2.
ZETA = 2.275


def p_wave(u, r):
    """A 2p wave: u is the distance along its own direction and r the distance from the nucleus, in pm."""
    return u / BOHR * np.exp(-ZETA * r / BOHR)


def p_pair(points, d, head_on, sign):
    """The sum (+1) or the difference (-1) of two 2p waves d pm apart along x, at the points (n, 3). Head on, the sum
    means that the two sides that face each other have the same sign."""
    x, y, z = np.asarray(points, float).T
    left, right = np.sqrt((x + d / 2) ** 2 + y * y + z * z), np.sqrt((x - d / 2) ** 2 + y * y + z * z)
    if head_on:
        return p_wave(x + d / 2, left) + sign * p_wave(-(x - d / 2), right)
    return p_wave(y, left) + sign * p_wave(y, right)


def p_dots(d, head_on, sign, count, seed=12, box=230.0):
    """Places of an electron in a pair of 2p waves, drawn by chance from the square: x, y in pm and the sign."""
    rng = np.random.default_rng(seed)
    top = 1.1 * float(np.max(p_pair(np.column_stack([a.ravel() for a in np.meshgrid(
        np.linspace(-150, 150, 121), np.linspace(-100, 100, 81), [0.0])]), d, head_on, sign) ** 2))
    out = []
    while len(out) < count:
        q = rng.uniform(-box, box, size=(200000, 3))
        w = p_pair(q, d, head_on, sign)
        ok = rng.uniform(0, top, size=len(q)) < w * w
        out += [(a, b, s) for (a, b, _), s in zip(q[ok], w[ok], strict=True)]
    return out[:count]


# A mix of one s wave and one p wave of the same size. w is the share of s in the electron, 1 - w that of p.
def amplitude(w, cosine):
    """The height of the mix in a direction, against that of the s wave; cosine is measured from the axis of the mix."""
    return math.sqrt(w) + math.sqrt(3 * (1 - w)) * cosine


def mix_angle(w):
    """The angle in degrees between two equal mixes on one atom."""
    return math.degrees(math.acos(-w / (1 - w)))


def in_front(w):
    """The share of the electron in the half of space towards which the mix points."""
    return (1 + math.sqrt(3 * w * (1 - w))) / 2


assert [round(mix_angle(w), 1) for w in (0, 1 / 4, 1 / 3, 1 / 2)] == [90.0, 109.5, 120.0, 180.0]
assert in_front(1 / 4) == 0.875 and in_front(0) == 0.5
# the share in front once more, by a sum over the directions
_u = (np.arange(200000) + 0.5) / 100000 - 1
_f = (0.5 + 1.5 * _u) ** 2
assert abs(_f[_u > 0].sum() / _f.sum() - 0.875) < 1e-6


def hull(points):
    """The outline round points of the plane."""
    pts = sorted({(round(float(a), 5), round(float(b), 5)) for a, b in points})

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def turned(v, turn, tilt):
    """A direction (x right, y up, z towards the reader) after a turn about y and a tilt towards the reader."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = v
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    return np.array([x, y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)])


def body(c, at, w, axis, k, back=True, colors=(DOWN, UP), light=0.55, width=0.8, stick=0.0):
    """The mix as a solid round its axis: the length in each direction is the chance to find the electron in it, k cm for
    the chance in a ball. The part with the plus sign has the first colour, the part with the minus sign the second.
    stick: how far a line along the axis goes beyond the tip of the large part."""
    e = np.asarray(axis, float) / np.linalg.norm(axis)
    side = np.cross(e, (0.0, 0.0, 1.0) if abs(e[2]) < 0.9 else (1.0, 0.0, 0.0))
    side /= np.linalg.norm(side)
    third = np.cross(e, side)
    flat = abs(e[2]) < 1e-9             # the axis lies in the page: the outline is the section, not the hull
    rounds = (0.0, math.pi) if flat else np.linspace(0, 2 * math.pi, 37)
    if flat:
        side, third = np.array([-e[1], e[0], 0.0]), np.array([0.0, 0.0, 1.0])
    parts = {0: [], 1: []}
    for t in rounds:
        run = {0: [], 1: []}
        for v in np.linspace(0, math.pi, 181):
            a = amplitude(w, math.cos(v))
            p = math.cos(v) * e + math.sin(v) * (math.cos(t) * side + math.sin(t) * third)
            run[0 if a >= 0 else 1].append(k * a * a * p)
        for i in run:
            parts[i] += run[i] if t == 0 or not flat else run[i][::-1]
    for i in [1, 0] if e[2] >= 0 else [0, 1]:
        if parts[i] and (i == 0 or back) and max(float(np.linalg.norm(q)) for q in parts[i]) > 0.02:
            out = [(q[0], q[1]) for q in parts[i]] if flat else hull([(q[0], q[1]) for q in parts[i]])
            c.path([(at[0] + q[0], at[1] + q[1]) for q in out], closed=True, fill=tint(colors[i], light), color=colors[i],
                   width=width)
    if stick:
        q = e * (k * amplitude(w, 1) ** 2 + stick)
        c.segment(at, (at[0] + q[0], at[1] + q[1]), color="ink", width=1.1)


CORNERS = [np.array(v) / math.sqrt(3) for v in ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1))]
