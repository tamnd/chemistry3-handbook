"""The chain of 16 carbon atoms in a coat of hydrogen or of fluorine, in angstrom, for fig:pan-coat and its moving figure.

Hydrogen: bond C-C 1.53, angle C-C-C 112.7 degrees, all bonds trans, C-H 1.09, H-C-H 107 degrees.
Fluorine: C-C 1.54, angle C-C-C 116 degrees, and each CF2 is turned by 168 degrees against the one before (15 in 7 turns), C-F 1.35, F-C-F 109.
The radii are those of van der Waals: H 1.20, C 1.70, F 1.47.
"""

import math

RADIUS = {"H": 1.20, "C": 1.70, "F": 1.47}
COAT = {"H": (1.53, 112.7, 180.0, 1.09, 107.0), "F": (1.54, 116.0, 168.0, 1.35, 109.0)}


def unit(v):
    n = math.sqrt(sum(x * x for x in v))
    return tuple(x / n for x in v)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def carbons(coat, n):
    """Points of a screw around the x axis with the bond, the angle and the turn of the coat."""
    bond, angle, turn = COAT[coat][:3]
    half, t = math.radians(angle) / 2, math.radians(turn)
    far = 2 * bond * math.sin(half)                                                     # from one carbon to the next but one
    # bond^2 = d^2 + 2 r^2 (1 - cos t) and far^2 = 4 d^2 + 2 r^2 (1 - cos 2t)
    a, b = 2 * (1 - math.cos(t)), 2 * (1 - math.cos(2 * t))
    r2 = (4 * bond**2 - far**2) / (4 * a - b)
    d, r = math.sqrt(bond**2 - a * r2), math.sqrt(r2)
    return [(d * k, r * math.cos(k * t), r * math.sin(k * t)) for k in range(n)]


def molecule(coat, n=16):
    """The atoms as (symbol, x, y, z), with the middle of the chain at the origin."""
    long, spread = COAT[coat][3], math.radians(COAT[coat][4]) / 2
    row = carbons(coat, n + 2)
    out = []
    for k in range(1, n + 1):
        p, before, after = row[k], row[k - 1], row[k + 1]
        away = unit(tuple(2 * p[i] - before[i] - after[i] for i in range(3)))
        side = unit(cross(tuple(after[i] - before[i] for i in range(3)), away))
        out.append(("C", *p))
        for s in (1, -1):
            out.append((coat, *(p[i] + long * (math.cos(spread) * away[i] + s * math.sin(spread) * side[i]) for i in range(3))))
        if k in (1, n):                                                                 # the third atom of the end stands about where the next carbon would be
            q = unit(tuple((before if k == 1 else after)[i] - p[i] for i in range(3)))
            out.append((coat, *(p[i] + long * q[i] for i in range(3))))
    middle = sum(a[1] for a in out if a[0] == "C") / n
    return [(s, x - middle, y, z) for s, x, y, z in out]


if __name__ == "__main__":
    for coat in "HF":
        atoms = molecule(coat)
        cs = [a[1:] for a in atoms if a[0] == "C"]
        print(coat, "rise", round(cs[1][0] - cs[0][0], 3), "bond", round(math.dist(cs[0], cs[1]), 3), "length", round(cs[-1][0] - cs[0][0], 2))
        xs = [a[1:] for a in atoms if a[0] == coat]
        print("  nearest neighbours of the coat", [round(d, 2) for d in sorted(math.dist(a, b) for i, a in enumerate(xs) for b in xs[:i])[::16][:4]])
