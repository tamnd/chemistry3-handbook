"""Shared by the figures of I2, Chapter 4: the five d orbitals as clouds in space with charges round them, and what point charges do to
their energies.

    cloud(c, (3.0, 2.0), "x2-y2", 1.2, charges=SIX)              # one cloud with six charges, seen from the front and a little above
    cloud(c, (3.0, 2.0), "xy", 1.2, turn=0, tilt=90, charges=RING)      # the same from above
    energies(CUBE)                                                # the five energies in gaps of the octahedron

A cloud is the surface on which the distance from the nucleus is the size of the angular part of the function, so its shape is computed;
the ring of z2 is drawn a little thinner than computed, so that one sees the hole. The place of an energy is the multipole of the fourth
order, and a second one with the factor T; T is worked out with Slater's 3d function of nickel(II) at 205 pm and is no measured number.
Run the file to check it.
"""

import math
from functools import lru_cache
from itertools import pairwise, product

import numpy as np
from _i2 import AIMS, BETWEEN, DISC, INSIDE, page, tint
from _i2_complex import HUE as LIGAND
from _i2_complex import _cut, centre
from _i2_complex import tex as word

FIVE = ("z2", "x2-y2", "xy", "xz", "yz")
TEX = {"z2": "z^2", "x2-y2": "x^2-y^2", "xy": "xy", "xz": "xz", "yz": "yz"}
HUE = {"z2": AIMS, "x2-y2": AIMS, "xy": BETWEEN, "xz": BETWEEN, "yz": BETWEEN}
GREY = "#64748B"
S = 1 / math.sqrt(3)
SIX = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
RING, AXIAL = SIX[:4], SIX[4:]
CUBE = tuple((a * S, b * S, d * S) for a, b, d in product((1, -1), repeat=3))
FOUR = tuple(p for p in CUBE if p[0] * p[1] * p[2] > 0)
AMPLITUDE = {"z2": lambda x, y, z: (3 * z * z - 1) / 2, "x2-y2": lambda x, y, z: x * x - y * y, "xy": lambda x, y, z: 2 * x * y,
             "xz": lambda x, y, z: 2 * x * z, "yz": lambda x, y, z: 2 * y * z}          # the largest size is 1 for each
H = math.sqrt(0.5)
LOBES = {"z2": ((0, 0, 1), (0, 0, -1)), "x2-y2": RING, "xy": ((H, H, 0), (-H, -H, 0), (H, -H, 0), (-H, H, 0)),
         "xz": ((H, 0, H), (-H, 0, -H), (H, 0, -H), (-H, 0, H)), "yz": ((0, H, H), (0, -H, -H), (0, H, -H), (0, -H, H))}


def digits(v):
    """A number as the book prints it: a comma from 10,000 on."""
    v = round(v)
    return f"{v:,}" if abs(v) >= 10000 else str(v)


def seen(p, turn, tilt):
    """A place in space as right, up, near. x comes to the reader and y goes to the right for turn 0; z is up. A tilt of 90 is the view
    from above, and with turn -90 x then goes to the right and y up."""
    a, e = math.radians(turn), math.radians(tilt)
    x, y, z = p
    flat = x * math.cos(a) + y * math.sin(a)
    return y * math.cos(a) - x * math.sin(a), z * math.cos(e) - flat * math.sin(e), flat * math.cos(e) + z * math.sin(e)


def _hull(pts):
    pts = sorted({(round(x, 5), round(y, 5)) for x, y in pts})

    def half(row):
        out = []
        for p in row:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]):
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def _lobe(name, way, turn, tilt):
    """The outline of one lobe on the page, for the size 1."""
    w = np.array(way, float)
    u = np.cross(w, (0.3, 0.5, 0.81))
    u /= np.linalg.norm(u)
    v = np.cross(w, u)
    pts = [(0.0, 0.0)]
    for t in np.linspace(0, 55, 23):
        for f in np.linspace(0, 360, 40, endpoint=False):
            a, b = math.radians(t), math.radians(f)
            d = w * math.cos(a) + math.sin(a) * (u * math.cos(b) + v * math.sin(b))
            g = AMPLITUDE[name](*d)
            if g * AMPLITUDE[name](*w) > 0:
                pts.append(seen(d * abs(g), turn, tilt)[:2])
    return _hull(pts)


def _ring(turn, tilt, near, a=0.36, b=0.13, n=60):
    """The half of the ring of z2 that is near to the reader, or the far half: the outline, the outer line and the inner line."""
    e = math.radians(tilt)
    if abs(math.sin(e)) < 0.05:                                           # seen from the side the ring is a bar with round ends
        ends = [math.radians(-90 + 180 * k / 20) for k in range(21)]
        out = [(a + b * math.cos(f), b * math.sin(f)) for f in ends] + [(-a - b * math.cos(f), -b * math.sin(f)) for f in ends]
        return out, out + out[:1], []
    start = math.pi if near else 0.0
    mid = [(a * math.cos(start + math.pi * k / n), a * math.sin(start + math.pi * k / n) * math.sin(e)) for k in range(n + 1)]
    out, inn = [], []
    for k in range(n + 1):
        f = start + math.pi * k / n
        nx, ny = math.cos(f) * abs(math.sin(e)), math.sin(f)              # upright to the ellipse
        size = math.hypot(nx, ny)
        nx, ny = nx / size, ny / size
        out.append((mid[k][0] + b * nx, mid[k][1] + b * ny))
        inn.append((mid[k][0] - b * nx, mid[k][1] - b * ny))
    inn = [p for p in inn if min(math.dist(p, q) for q in mid) > b - 1e-3]          # no fold at the ends of a flat ring
    return out + inn[::-1], out, inn


def charge(c, p, r=0.17, hue=INSIDE):
    """A negative charge: a small ball with a minus."""
    c.circle(p, r, fill=tint(hue, 0.7), color=hue, width=1.0)
    c.segment((p[0] - 0.55 * r, p[1]), (p[0] + 0.55 * r, p[1]), color=hue, width=1.6)


def cloud(c, o, name, s=1.0, turn=28.0, tilt=20.0, hue=None, charges=(), reach=1.3, r=0.17, axes=1.0, letters=False, metal=0.07, light=0.58):
    """One d orbital at o, whose longest lobe is s long, with charges at reach times s. axes is the length of the thin axes in lobes, 0
    for none, letters writes x, y, z at their ends. Gives the places of the charges on the page."""
    hue = hue or HUE[name]
    parts, spots = [], []

    def put(p):
        x, y, z = seen(p, turn, tilt)
        return (o[0] + s * x, o[1] + s * y), z
    if axes:
        for k, word in enumerate("xyz"):
            for sign in (1, -1):
                p = [0.0, 0.0, 0.0]
                p[k] = sign * axes
                at, z = put(p)
                if math.dist(at, o) > 0.02:
                    parts.append((z * 0.5 - 0.02, lambda at=at: c.segment(o, at, color="muted", width=0.7)))
                if letters and sign == 1 and math.dist(at, o) > 0.05:
                    d = math.dist(at, o)
                    q = (at[0] + 0.2 * (at[0] - o[0]) / d, at[1] + 0.2 * (at[1] - o[1]) / d)
                    parts.append((9, lambda q=q, word=word: c.label(q, word, pos="center", gap=0, color="muted", size="footnotesize")))
    for way in LOBES[name]:
        z = seen(way, turn, tilt)[2]
        pts = [(o[0] + s * x, o[1] + s * y) for x, y in _lobe(name, way, turn, tilt)]
        parts.append((0.55 * z, lambda pts=pts: c.polygon(pts, fill=tint(hue, light), color=hue, width=1.0)))
    if name == "z2":
        for near in (False, True):
            field, out, inn = ([(o[0] + s * x, o[1] + s * y) for x, y in line] for line in _ring(turn, tilt, near))

            def draw(field=field, out=out, inn=inn):
                c.polygon(field, fill=tint(hue, light), color=None, width=0)
                c.path(out, color=hue, width=1.0)
                if len(inn) > 1:
                    c.path(inn, color=hue, width=1.0)
            parts.append(((0.05 if near else -0.05) if tilt < 80 else -0.9 + 0.01 * near, draw))
    if metal:
        parts.append((0.0, lambda: c.circle(o, metal, fill="ink", color="ink", width=0.5)))
    for p in charges:
        at, z = put([reach * u for u in p])
        spots.append(at)
        parts.append((z, lambda at=at: charge(c, at, r)))
    for _, draw in sorted(parts, key=lambda q: q[0]):
        draw()
    return spots


# --- the energies

@lru_cache(maxsize=1)
def _sphere():
    u, w = np.polynomial.legendre.leggauss(16)
    f = np.arange(32) * 2 * math.pi / 32
    z, p = np.meshgrid(u, f, indexing="ij")
    weight = np.outer(w, np.full(32, 2 * math.pi / 32))
    r = np.sqrt(1 - z * z)
    x, y = r * np.cos(p), r * np.sin(p)
    clouds = {}
    for name in FIVE:
        d = AMPLITUDE[name](x, y, z) ** 2
        clouds[name] = weight * d / (weight * d).sum()
    return x, y, z, clouds


def part(charges, order, name):
    """What the charges do to one cloud in the order 2 or 4, for the distance 1 or, for a charge that is further away, its own distance."""
    x, y, z, clouds = _sphere()
    total = 0.0
    for p in charges:
        d = math.hypot(*p)
        t = (x * p[0] + y * p[1] + z * p[2]) / d
        leg = (3 * t * t - 1) / 2 if order == 2 else (35 * t ** 4 - 30 * t * t + 3) / 8
        total += float((clouds[name] * leg).sum()) / d ** (order + 1)
    return total


NICKEL = {"zeta": (28 - 18 - 0.35 * 7) / 3, "pm": 205.3}              # Slater's rule for 3d with eight electrons; distance of [Ni(H2O)6]2+
_a = NICKEL["pm"] / 52.9177
R2, R4 = 14 / NICKEL["zeta"] ** 2, 315 / NICKEL["zeta"] ** 4          # mean square and mean fourth power of the distance, in bohr
GAP_UNIT = part(SIX, 4, "z2") - part(SIX, 4, "xy")                     # the gap of six charges in the order 4
T = (R2 / _a ** 3) / (R4 / _a ** 5 * GAP_UNIT)                         # the order 2 for one charge, in gaps of the octahedron


def energies(charges, t=T):
    """The five energies about their mean, in gaps of the octahedron with the same charges at the same distance."""
    return {name: part(charges, 4, name) / GAP_UNIT + t * part(charges, 2, name) for name in FIVE}


# --- small things for the pages

def stair(c, x, y, k, rows, w=1.5, side=1, names=True, size="footnotesize"):
    """Levels as short lines: rows has (energy, how many, colour, words). y is the height of the energy zero, k the cm for one unit. side
    1 writes the words on the right and -1 on the left. Gives the heights."""
    out = []
    one = 0.42
    for energy, count, hue, words in rows:
        h = y + k * energy
        wide = count * one + (count - 1) * 0.12
        for i in range(count):
            a = x - wide / 2 + i * (one + 0.12)
            c.segment((a, h), (a + one, h), color=hue, width=2.2)
        if names and words:
            c.text((x + side * (w / 2 + 0.15), h), words, pos="right" if side > 0 else "left", gap=0, color=hue, size=size)
        out.append(h)
    return out


def d(name):
    return rf"$\mathrm{{d}}_{{{TEX[name]}}}$"


def model(c, o, metal, atoms, turn, tilt, scale, rm=0.36, r=0.32, words=True, stick=2.4):
    """A metal with its neighbours in space, at the places of a crystal. atoms has (ligand or atom, place in pm). Drawn from the back to
    the front. Gives the places on the page in the order of atoms."""
    at = [seen(p, turn, tilt) for _, p in atoms]
    spot = [(o[0] + scale * x * (1 + z / 2400), o[1] + scale * y * (1 + z / 2400)) for x, y, z in at]

    def one(k):
        kind, size, z = atoms[k][0], r * (1 + at[k][2] / 1000), at[k][2]
        if math.dist(o, spot[k]) > rm + size:
            a, b, _ = _cut(o, spot[k], rm if z < 0 else 0.6 * rm, size)
            c.segment(a, b, color="ink" if z > -20 else "muted", width=stick if z > -20 else 0.6 * stick)
        c.circle(spot[k], size, fill=tint(LIGAND[kind], 0.62 if z > -20 else 0.82), color=LIGAND[kind], width=1.1)
        if words:
            c.label(spot[k], word(kind), pos="center", size="footnotesize", tick=True, gap=0)
    order = sorted(range(len(atoms)), key=lambda k: at[k][2])
    for k in order:
        if at[k][2] < 0:
            one(k)
    centre(c, o, metal, rm)
    for k in order:
        if at[k][2] >= 0:
            one(k)
    return spot


def light(w):
    """The colour of light of the wavelength w in nm on a page, for 400 to 700."""
    stops = ((400, (76, 29, 149)), (440, (37, 60, 220)), (480, (14, 140, 210)), (510, (16, 160, 90)), (550, (90, 180, 30)), (580, (235, 200, 20)),
             (610, (240, 130, 20)), (650, (215, 40, 35)), (700, (130, 15, 20)))
    for (a, x), (b, y) in pairwise(stops):
        if w <= b:
            f = max(0.0, (w - a) / (b - a))
            return "#" + "".join(f"{round(u + f * (v - u)):02X}" for u, v in zip(x, y, strict=True))
    return "#820F14"


def formula(words):
    return rf"$\mathrm{{{words}}}$"


def panel(c, x0, y0, x1, y1, title="", bold=False, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="light", width=1.0, fill=fill)
    if title:
        c.text(((x0 + x1) / 2, y1 - 0.33), rf"\strut \textbf{{{title}}}" if bold else rf"\strut {title}", color="ink" if bold else "muted", gap=0)


def check():
    near = lambda a, b, e=1e-9: abs(a - b) < e
    six = energies(SIX)
    assert all(near(six[n], 0.6) for n in ("z2", "x2-y2")) and all(near(six[n], -0.4) for n in ("xy", "xz", "yz"))
    assert near(sum(six.values()), 0)
    four, cube = energies(FOUR), energies(CUBE)
    assert near(four["z2"] - four["xy"], -4 / 9) and near(cube["z2"] - cube["xy"], -8 / 9)
    assert near(four["z2"], -4 / 15) and near(four["xy"], 8 / 45)                   # -0.6 and +0.4 of its own gap
    for t in (0.0, 1.0, 2.0, T):
        flat = energies(RING, t)
        assert near(flat["x2-y2"] - flat["xy"], 1) and near(sum(flat.values()), 0)
        two = energies(AXIAL, t)
        assert all(near(flat[n] + two[n], six[n]) for n in FIVE)
        assert near(two["x2-y2"], two["xy"]) and near(two["xz"], two["yz"])
    assert 2.4 < T < 2.7
    flat, two = energies(RING), energies(AXIAL)
    assert flat["x2-y2"] > flat["xy"] > flat["xz"] > flat["z2"] and two["z2"] > two["xz"] > two["xy"]
    corner = CUBE[0]
    angle = lambda a: math.degrees(math.acos(sum(u * v for u, v in zip(a, corner, strict=True))))
    assert near(angle((0, 0, 1)), 54.7356, 1e-3) and near(angle((H, H, 0)), 35.2644, 1e-3)
    print("Chapter 4 of I2: checked, T =", round(T, 3), {k: round(v, 2) for k, v in flat.items()}, {k: round(v, 2) for k, v in two.items()})


__all__ = [
    "AIMS",
    "AXIAL",
    "BETWEEN",
    "CUBE",
    "DISC",
    "FIVE",
    "FOUR",
    "GREY",
    "HUE",
    "INSIDE",
    "LOBES",
    "NICKEL",
    "RING",
    "SIX",
    "TEX",
    "H",
    "T",
    "charge",
    "check",
    "cloud",
    "d",
    "energies",
    "formula",
    "light",
    "model",
    "page",
    "panel",
    "seen",
    "stair",
    "tint",
]

if __name__ == "__main__":
    check()
