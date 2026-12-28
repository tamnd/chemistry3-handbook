"""The clouds between two metal atoms for I3, Chapter 14: outlines of σ, π and δ from two d orbitals, seen from a little above and beside.

    for sign, path in outlines("delta"): ...               # the farther parts come first

The metals lie on z at -1 and 1, and the outline is where the wave has a third of its largest value. Each orbital is the product of its
angular part and exp(-4 r), so the shape is right in kind and says nothing about a real size or energy. Run the file to check it.
"""

import functools
import math

import numpy as np

from chb.figlib.physics import contour

DECAY, LEVEL = 4.0, 0.33
TURN, TILT = math.radians(28), math.radians(20)                         # the line of the metals lies to the right, turned towards the reader
RIGHT = np.array((math.sin(TURN) * -1, 0.0, math.cos(TURN)))            # the page as three directions in space
NEAR = np.array((math.cos(TURN) * math.cos(TILT), math.sin(TILT), math.sin(TURN) * math.cos(TILT)))
UP = np.cross(NEAR, RIGHT)
PART = {"sigma": lambda x, y, z: z * z - (x * x + y * y) / 2, "pi": lambda x, y, z: y * z, "pi2": lambda x, y, z: x * z, "delta": lambda x, y, z: x * y}
FACE = {"sigma": 1, "pi": -1, "pi2": -1, "delta": 1}                    # the sign of the second orbital, so that the facing lobes agree
NAMES = tuple(PART)


def wave(name, x, y, z, sign=1):
    """Two orbitals, one on each metal. sign = 1 binds and sign = -1 loosens."""
    f = PART[name]
    a, b = np.sqrt(x * x + y * y + (z + 1) ** 2), np.sqrt(x * x + y * y + (z - 1) ** 2)
    return f(x, y, z + 1) * np.exp(-DECAY * a) + sign * FACE[name] * f(x, y, z - 1) * np.exp(-DECAY * b)


def page(p):
    """A place in space on the page: right and up."""
    return float(np.dot(p, RIGHT)), float(np.dot(p, UP))


@functools.cache
def outlines(name, n=130):
    """The parts of the cloud as (sign of the wave, closed path on the page), the farther ones first."""
    us, vs, ws = np.linspace(-2.9, 2.9, n + 1), np.linspace(-2.1, 2.1, n + 1), np.linspace(-2.9, 2.9, 120)
    grid = [us[None, :, None] * RIGHT[k] + vs[:, None, None] * UP[k] + ws[None, None, :] * NEAR[k] for k in range(3)]
    x, y, z = grid
    f = wave(name, x, y, z)
    top = np.abs(f).max()
    if name == "sigma":
        near = x * NEAR[0] + y * NEAR[1] > 0
        parts = [(1, z < -1), (1, abs(z) <= 1), (1, z > 1)] + [(-1, (z * s > 0) & (near == h)) for s in (-1, 1) for h in (False, True)]
    elif name == "delta":
        parts = [(s * t, (x * s > 0) & (y * t > 0) & (z * h > 0)) for s in (-1, 1) for t in (-1, 1) for h in (-1, 1)]
    else:
        side = y if name == "pi" else x
        parts = [(s, (side * h > 0) & m) for s in (-1, 1) for h in (-1, 1) for m in (z < -1, abs(z) <= 1, z > 1)]
    out = []
    for sign, mask in parts:
        g = np.where(mask, sign * f, 0.0)
        flat = g.max(axis=2)
        if flat.max() < LEVEL * top:
            continue
        depth = float((ws[None, None, :] * (g > LEVEL * top)).sum() / (g > LEVEL * top).sum())

        def look(u, v, flat=flat):
            return flat[round((v + 2.1) / 4.2 * n), round((u + 2.9) / 5.8 * n)]
        out += [(depth, sign, tuple(p)) for p in contour(look, (-2.9, 2.9, -2.1, 2.1), LEVEL * top, n) if len(p) > 8]
    return [(s, p) for _, s, p in sorted(out, key=lambda t: t[0])]


def overlap(name):
    """How much of the one orbital meets the other, from -1 to 1, on a grid in space."""
    a = np.linspace(-4, 4, 81)
    x, y, z = np.meshgrid(a, a, a, indexing="ij")
    f = PART[name]
    one = f(x, y, z + 1) * np.exp(-DECAY * np.sqrt(x * x + y * y + (z + 1) ** 2))
    two = FACE[name] * f(x, y, z - 1) * np.exp(-DECAY * np.sqrt(x * x + y * y + (z - 1) ** 2))
    return float((one * two).sum() / math.sqrt((one ** 2).sum() * (two ** 2).sum()))


def check():
    s, p, q, d = (overlap(name) for name in NAMES)
    assert abs(p - q) < 1e-9 and p > 2 * d > 0 and s > 0, (s, p, q, d)
    print(f"overlap: sigma {s:.3f}, pi {p:.3f}, delta {d:.3f}")
    assert abs(np.dot(RIGHT, NEAR)) < 1e-12 and abs(np.linalg.norm(UP) - 1) < 1e-12
    print("the clouds between two metals: checked")


if __name__ == "__main__":
    check()
