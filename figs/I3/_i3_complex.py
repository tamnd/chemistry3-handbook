"""Molecules in space for the figures of I3: balls and sticks from places in angstroms, with the nearer things drawn later.

    mol = Mol().atom("M", (0, 0, 0)).carbonyl(0, (0, 0, 1), 1.91)
    draw(c, (3.0, 3.0), mol, turn=20, tilt=15, scale=0.5)

A place is (x, y, z): x comes to the reader, y goes to the right and z goes up for turn 0 and tilt 0. Places from a crystal stand in
_i3_numbers.py with their record. An idealised molecule is built from typical, rounded distances, and no figure prints them.
"""

import math

from _i3 import CARBON, CHLORINE, DISC, EDGE, HYDROGEN, NITROGEN, OXYGEN, PHOSPHINE

from chb.figlib import tint

HUE = {"C": CARBON, "O": OXYGEN, "H": HYDROGEN, "P": PHOSPHINE, "Cl": CHLORINE, "N": NITROGEN}
SIZE = {"M": 0.62, "C": 0.3, "O": 0.36, "H": 0.24, "P": 0.46, "Cl": 0.46, "N": 0.36}               # radii of the balls in angstroms


def unit(p):
    n = math.sqrt(sum(u * u for u in p))
    return tuple(u / n for u in p)


def add(p, q, s=1.0):
    return tuple(a + s * b for a, b in zip(p, q, strict=True))


def seen(p, turn, tilt):
    """A place in space as right, up, near."""
    a, e = math.radians(turn), math.radians(tilt)
    x, y, z = p
    flat = x * math.cos(a) + y * math.sin(a)
    return y * math.cos(a) - x * math.sin(a), z * math.cos(e) - flat * math.sin(e), flat * math.cos(e) + z * math.sin(e)


class Mol:
    """atoms are (kind, place), bonds are (i, j). A kind outside SIZE is a metal and has its sign on the ball."""

    def __init__(self, atoms=(), bonds=()):
        self.atoms, self.bonds = list(atoms), list(bonds)

    def atom(self, kind, place, *to):
        self.atoms.append((kind, tuple(place)))
        self.bonds += [(k, len(self.atoms) - 1) for k in to]
        return self

    def carbonyl(self, metal, way, far, long=1.14):
        """Carbon monoxide on a metal: the way from it, the distance to carbon, and from carbon to oxygen."""
        p, u = self.atoms[metal][1], unit(way)
        self.atom("C", add(p, u, far), metal)
        return self.atom("O", add(p, u, far + long), len(self.atoms) - 1)


def laid(mol, middle, right, up):
    """The molecule moved and turned: middle becomes zero, right the y axis, and up lies as near to z as it goes."""
    dot = lambda a, b: sum(s * t for s, t in zip(a, b, strict=True))
    y = unit(right)
    z = unit(add(up, y, -dot(up, y)))
    x = (y[1] * z[2] - y[2] * z[1], y[2] * z[0] - y[0] * z[2], y[0] * z[1] - y[1] * z[0])
    return Mol([(k, tuple(dot(add(p, middle, -1), w) for w in (x, y, z))) for k, p in mol[0]], mol[1])


def draw(c, o, mol, turn=20, tilt=15, scale=0.5, letters=(), size=1.0, stick=2.6, far=0.0, pale=()):
    """The molecule with its zero at o. scale is centimetres for one angstrom. letters are kinds that get their sign, as metals do. pale atoms are
    drawn in a light tone. Gives the places on the page."""
    at = [seen(p, turn, tilt) for _, p in mol.atoms]
    spot = [(o[0] + scale * x, o[1] + scale * y) for x, y, _ in at]
    radius = [(0.42 if k == "H" and k in letters else SIZE.get(k, SIZE["M"])) * size for k, _ in mol.atoms]
    things = [(z, 1, k) for k, (_, _, z) in enumerate(at)]
    for i, j in mol.bonds:
        if at[i][2] > at[j][2]:
            i, j = j, i
        things.append((at[i][2] + 1e-4, 0, (i, j)))
    for _, what, who in sorted(things, key=lambda t: (t[0], t[1])):
        if what == 0:
            i, j = who                                                  # i is the far one: the stick leaves its surface
            d = [q - p for p, q in zip(at[i], at[j], strict=True)]
            n = math.sqrt(sum(u * u for u in d)) or 1.0
            p = (spot[i][0] + scale * radius[i] * d[0] / n, spot[i][1] + scale * radius[i] * d[1] / n)
            q = tuple(a + 0.25 * (b - a) for a, b in zip(p, spot[j], strict=True))
            c.segment(q, spot[j], color="white", width=stick + 1.6)
            c.segment(p, spot[j], color="#CBD5E1" if i in pale or j in pale else "#7B8797", width=stick)
        else:
            kind = mol.atoms[who][0]
            hue = HUE.get(kind)
            light = who in pale
            c.circle(spot[who], scale * radius[who], fill=tint(hue, 0.9 if light else 0.62) if hue else DISC,
                     color=tint(hue, 0.55) if hue and light else hue or EDGE, width=1.0)
            if (hue is None and kind != "M") or kind in letters:
                c.label(spot[who], rf"\mathrm{{{kind}}}", pos="center", gap=0, size="scriptsize", tick=True)
    return spot


# --- idealised molecules, with typical distances

SIX = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
S = 1 / math.sqrt(3)
FOUR = ((S, S, S), (-S, -S, S), (S, -S, -S), (-S, S, -S))
FIVE = ((0, 0, 1), (0, 0, -1), *((math.cos(math.radians(a)), math.sin(math.radians(a)), 0) for a in (0, 120, 240)))


def star(metal, ways, far):
    """One metal with carbon monoxide in each of the ways."""
    m = Mol().atom(metal, (0, 0, 0))
    for w in ways:
        m.carbonyl(0, w, far)
    return m


def cobalt_pair():
    """The molecule with two cobalt and two bridges, along y. It is the shape with three bridges, with one bridge left out."""
    half, far = 1.26, 1.8
    m = Mol().atom("Co", (0, -half, 0)).atom("Co", (0, half, 0), 0)
    for a in (55, 125):                                                 # the angle of a bridge from x toward z
        b = math.radians(a)
        m.atom("C", (1.45 * math.cos(b), 0, 1.45 * math.sin(b)), 0, 1)
        m.atom("O", (2.62 * math.cos(b), 0, 2.62 * math.sin(b)), len(m.atoms) - 1)
    lean = math.radians(59)
    for k, s in ((0, -1), (1, 1)):
        for a in (90, 210, 330):
            b = math.radians(a)
            m.carbonyl(k, (math.sin(lean) * math.cos(b), s * math.cos(lean), math.sin(lean) * math.sin(b)), far)
    return m


def ring(m, metal, way, high, to_metal=False, n=5, side=1.41, start=0.0):
    """A flat ring of n carbon atoms, high above the metal in the direction way."""
    p, w = m.atoms[metal][1], unit(way)
    u = unit((w[1], -w[0], 0) if abs(w[2]) < 0.9 else (1, 0, 0))
    u = unit(add(u, w, -sum(a * b for a, b in zip(u, w, strict=True))))
    v = (w[1] * u[2] - w[2] * u[1], w[2] * u[0] - w[0] * u[2], w[0] * u[1] - w[1] * u[0])
    r = side / (2 * math.sin(math.pi / n))
    first = len(m.atoms)
    for k in range(n):
        a = math.radians(start) + 2 * math.pi * k / n
        m.atom("C", add(add(add(p, w, high), u, r * math.cos(a)), v, r * math.sin(a)), *([metal] if to_metal else []))
    m.bonds += [(first + k, first + (k + 1) % n) for k in range(n)]
    return m


def check():
    for ways in (SIX, FOUR, FIVE):
        assert all(abs(sum(u * u for u in w) - 1) < 1e-9 for w in ways)
    m = cobalt_pair()
    d = [math.dist(m.atoms[k][1], m.atoms[2][1]) for k in (0, 1)]
    assert abs(d[0] - d[1]) < 1e-9 and 1.9 < d[0] < 1.95 and sum(k == "O" for k, _ in m.atoms) == 8
    print("the molecules of I3: checked")


if __name__ == "__main__":
    check()
