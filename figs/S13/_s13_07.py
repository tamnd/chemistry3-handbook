"""Shared by the figures of S13, Chapter 7: clouds of dots for hydrogen, slices through them, boxes for the rooms, and the
colours of the subshells.

Each dot is one place of the electron, drawn by chance from the square of the orbital with a fixed seed, so a figure looks the
same each time. Lengths are in nanometres. The nucleus is at rest, as in `chb.orbitals`.
"""

import math
import random

import numpy as np
from _s13 import ELECTRON, PROTON
from _s13 import page as canvas

from chb import orbitals
from chb.figlib import boxes, tint
from chb.figlib.models import view

A0 = 0.0529177210544                                                              # nm, CODATA 2022
SUB = {"s": "#1D4ED8", "p": "#4D7C0F", "d": "#A16207", "f": "#6B7280"}            # always with the letter beside it
ROOMS = {"s": 1, "p": 3, "d": 5, "f": 7}


def inside(r):
    """The part of the looks at hydrogen in its lowest state that finds the electron nearer than r (in nm)."""
    x = r / A0
    return 1 - math.exp(-2 * x) * (1 + 2 * x + 2 * x * x)


def holds(part):
    """The distance in nm that holds this part of the looks at hydrogen in its lowest state."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if inside(mid) < part else (lo, mid)
    return lo


# The numbers of the text of 7.1.
assert round(holds(0.9), 2) == 0.14 and round(holds(0.99), 2) == 0.22 and round(100 * inside(0.03)) == 11


def looks(count, seed, n=1, l=0, m=0):
    """`count` looks at hydrogen in one orbital: rows of x, y, z in nm."""
    return orbitals.cloud(n, l, m, count, seed)[:, :3] * A0


def cut(n, l, m, count, half, seed=7, plane="yz"):
    """Dots in a thin slice through the nucleus, seen from the front: rows of two lengths in nm. `half` is half the width of the
    frame. The slice is drawn from the square of the orbital in the plane."""
    rng = np.random.default_rng(seed)
    put = {"yz": lambda a, b: np.stack([0 * a, a, b], -1), "xy": lambda a, b: np.stack([a, b, 0 * a], -1)}[plane]
    grid = np.linspace(-half, half, 401)
    a, b = np.meshgrid(grid, grid)
    top = float((orbitals.psi(n, l, m, put(a, b) / A0) ** 2).max())
    if l == 0:
        top = float(orbitals.psi(n, l, m, np.zeros((1, 3)))[0] ** 2)
    out = []
    while len(out) < count:
        u, v, w = rng.uniform(-half, half, 40000), rng.uniform(-half, half, 40000), rng.uniform(0, top, 40000)
        keep = orbitals.psi(n, l, m, put(u, v) / A0) ** 2 > w
        out += list(zip(u[keep], v[keep], strict=True))
    return np.array(out[:count])


def page(c, width, height):
    """The page of `_s13`, at exactly 1 cm for 1 cm: the dots of `speckle` are raw TikZ, which no scale moves."""
    canvas(c, width, height)
    c.fixed = 1.0


def speckle(c, points, colour=ELECTRON, size=0.9, layer=2):
    """Many small round dots, as a few long paths, so that the file stays small. Only after the `page` of this file."""
    points = list(points)
    red, green, blue = (int(colour[k:k + 2], 16) for k in (1, 3, 5))
    for i in range(0, len(points), 400):
        body = " ".join(f"({x:.3f},{y:.3f})--+(0.002,0)" for x, y in points[i:i + 400])
        c.raw(f"\\draw[draw={{rgb,255:red,{red};green,{green};blue,{blue}}},line cap=round,line width={size}pt] {body};", layer=layer)


def few(c, points, r, colour=ELECTRON):
    """Some hundred dots as balls, for a panel that has a scale of its own."""
    for p in points:
        c.circle(p, r, n=6, fill=colour, color=None)


def field(c, x, y, w, h):
    """The pale ground of a frame with its lower left corner at (x, y)."""
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="muted", width=0.5, fill="#F8FAFC", layer=0)


def spot(c, x, y, r=0.05):
    """The nucleus, far too large, as each caption says."""
    c.circle((x, y), r, color="white", fill=PROTON, width=0.4, layer=4)


def ruler(c, x, y, scale, nm):
    """A bar of `nm` nanometres with its middle at (x, y); scale is in cm for 1 nm."""
    w = nm * scale / 2
    c.segment((x - w, y), (x + w, y), color="ink", width=1.2)
    for s in (-w, w):
        c.segment((x + s, y - 0.06), (x + s, y + 0.06), color="ink", width=0.8)
    c.label((x, y - 0.04), rf"{nm:g}\ \mathrm{{nm}}", pos="below", size="footnotesize", gap=2, tick=True)


def turned(c, at, points, scale, turn=30.0, tilt=15.0, axes=1.7, size=0.9, colour=ELECTRON):
    """A cloud in space with its three axes. x points toward the reader, y to the right and z up."""
    at = np.asarray(at, float)
    for name, a in (("x", (0, 0, 1)), ("y", (1, 0, 0)), ("z", (0, 1, 0))):
        q = axes * view(a, turn, tilt)[:2]
        c.segment(at - q, at + q, color="muted", width=0.5, layer=1)
        c.label(at + q, name, pos=math.degrees(math.atan2(q[1], q[0])), tick=True, size="footnotesize")
    seen = view(points[:, [1, 2, 0]], turn, tilt)
    speckle(c, (at + scale * p[:2] for p in seen), size=size, colour=colour)


def room(c, x, y, arrows="", side=0.6, kind=None, width=0.9):
    """One box with its lower left corner at (x, y): a room with its electrons, "u", "d", "ud" or ""."""
    colour = SUB[kind] if kind else "ink"
    c.path([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], closed=True, color=colour, width=width,
           fill=tint(SUB[kind], 0.86) if kind else "white", layer=2)
    if arrows:
        boxes.spin(c, x + side / 2, y + side / 2, arrows, side, color="ink")


def flat(c, x, y, name, held=None, side=0.6, below=True, size=""):
    """The rooms of a subshell side by side, with its name. held is the count of its electrons. Gives the right end."""
    k = ROOMS[name[1]]
    each = boxes.fill(held, k) if held is not None else [""] * k
    for i in range(k):
        room(c, x + i * side, y, each[i], side, name[1])
    word = rf"{name[0]}\mathrm{{{name[1]}}}"
    if below:
        c.label((x + k * side / 2, y), word, pos="below", gap=2, size=size)
    else:
        c.label((x, y + side / 2), word, pos="left", gap=3, size=size)
    return x + k * side


def cross(c, x, y, s=0.3, width=2.4):
    for d in (-1, 1):
        c.segment((x - s, y - d * s), (x + s, y + d * s), color=PROTON, width=width, layer=5)


def sign(c, x, y, a=1.9, colour="#374151", nucleus=0.3, ball=0.15, at=(35, 150, 265)):
    """The famous sign with its middle at (x, y): a ball, three long tracks and a small ball on each."""
    out = []
    for k, q in enumerate((90, 30, 150)):
        t = math.radians(q)
        place = lambda s, t=t: (x + a * math.cos(s) * math.cos(t) - 0.36 * a * math.sin(s) * math.sin(t),  # noqa: E731
                                y + a * math.cos(s) * math.sin(t) + 0.36 * a * math.sin(s) * math.cos(t))
        c.path([place(math.radians(s)) for s in range(0, 360, 4)], closed=True, color=colour, width=2.2, layer=1)
        out.append(place(math.radians(at[k])))
        c.circle(out[-1], ball, color="white", fill=colour, width=1.0, layer=3)
    c.circle((x, y), nucleus, color="white", fill=colour, width=1.0, layer=3)
    return out


def lithium(count, seed=3):
    """Looks at lithium by a rough model: two electrons that feel 2.70 plus charges and one, farther out, that feels 1.30 (the
    rules of Slater). Gives two lists of flat places in nm, one for the two inner electrons and one for the outer one."""
    rnd = random.Random(seed)

    def one(power, zeta):
        r = rnd.gammavariate(power, 1 / (2 * zeta)) * A0
        z, t = rnd.uniform(-1, 1), rnd.uniform(0, 2 * math.pi)
        return r * math.sqrt(1 - z * z) * math.cos(t), r * z

    return [one(3, 2.70) for _ in range(2 * count // 3)], [one(5, 1.30 / 2) for _ in range(count - 2 * count // 3)]


__all__ = ["A0", "ROOMS", "SUB", "cross", "cut", "few", "field", "flat", "holds", "inside", "lithium", "looks", "page", "room", "ruler", "sign", "speckle",
           "spot", "turned"]
