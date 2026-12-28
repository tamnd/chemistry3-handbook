"""The shapes of drops for P8, Chapter 1, from the balance of tension and weight, and the numbers that several figures share.

Lengths are in units of the capillary length. The angle p of the outline against the horizontal grows along the outline by
2 b + z - sin(p) / r for a drop that lies and by 2 b - z - sin(p) / r for a drop that hangs, where b is the curvature at the tip.
"""

import csv
import math
import os

G = 9.80665
LC = 1000 * math.sqrt(0.07197 / (997.05 * G))      # mm, water at 25 °C
RAYLEIGH = [(0.169, 4.06), (0.220, 3.90), (0.277, 3.78), (0.441, 3.73), (0.708, 3.80), (1.16, 3.97), (2.58, 4.13)]


def outline(b, sign, stop, ds=0.002):
    """The outline from the tip, a list of (r, z, p, volume), until stop(r, z, p) is true."""
    r = z = p = v = 0.0
    out = [(r, z, p, v)]

    def slope(r, z, p):
        return math.cos(p), math.sin(p), b if r < 1e-9 else 2 * b + sign * z - math.sin(p) / r

    while not stop(r, z, p) and len(out) < 20000:
        a = slope(r, z, p)
        m = slope(r + a[0] * ds / 2, z + a[1] * ds / 2, p + a[2] * ds / 2)
        r2, z2 = r + m[0] * ds, z + m[1] * ds
        if r2 <= 0:
            break
        v += math.pi * ((r + r2) / 2) ** 2 * (z2 - z)
        r, z, p = r2, z2, p + m[2] * ds
        out.append((r, z, p, v))
    return out


def lying(d):
    """The right half of a drop that lies on a table that it does not wet, from the top to the foot. d is the width in mm that it
    would have as a ball. Gives (r, z) in mm with the table at z = 0."""
    want = math.pi / 6 * (d / LC) ** 3
    lo, hi = -9.0, 4.0
    for _ in range(40):
        mid = (lo + hi) / 2
        o = outline(math.exp(mid), 1, lambda r, z, p: p >= math.pi, 0.004 if d > 1.5 else 0.001)
        lo, hi = (mid, hi) if o[-1][3] > want else (lo, mid)
    top = o[-1][1]
    return [(LC * r, LC * (top - z)) for r, z, _, _ in o]


def hanging(b, radius):
    """The right half of a drop that hangs from a tube of the radius (in capillary lengths), from the tip up to the tube, for the
    curvature b at the tip. The outline ends where it comes back to the tube, or where it first reaches it if it never gets
    wider."""
    o = outline(b, -1, lambda r, z, p: p > math.pi / 2 and r <= radius)
    return [(r, z) for r, z, _, _ in o], o[-1][3]


def necking(radius):
    """The right half of a drop in the moment before it breaks, drawn by hand: a round belly, a neck, and the tube. The tip is at
    z = 0 and the tube at z = 3, in capillary lengths."""
    belly = [(0.93 * math.sin(a), 0.93 - 0.93 * math.cos(a)) for a in [math.radians(2.2 * n) for n in range(56)]]
    r0, z0 = belly[-1]
    s0 = (belly[-1][0] - belly[-2][0]) / (belly[-1][1] - belly[-2][1])
    knots = [(r0, z0, s0), (0.16, 2.2, 0.0), (radius, 3.0, 0.9)]
    out = belly
    for (ra, za, sa), (rb, zb, sb) in zip(knots, knots[1:], strict=False):
        h = zb - za
        for n in range(1, 25):
            t = n / 24
            out.append(((2 * t ** 3 - 3 * t * t + 1) * ra + (t ** 3 - 2 * t * t + t) * h * sa + (3 * t * t - 2 * t ** 3) * rb
                        + (t ** 3 - t * t) * h * sb, za + h * t))
    return out


def share(x):
    """The share of the ideal weight that falls, between the points of Rayleigh. x is (capillary length / radius) squared."""
    for (a, fa), (b, fb) in zip(RAYLEIGH, RAYLEIGH[1:], strict=False):
        if a <= x <= b:
            return (fa + (fb - fa) * math.log(x / a) / math.log(b / a)) / (2 * math.pi)
    raise ValueError("outside the table of Rayleigh")


def tear(x, y, r, tip):
    """A round drop with a sharp tail that ends at the height tip above the middle."""
    t = math.degrees(math.asin(r / tip))
    arc = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in [180 - t + (180 + 2 * t) * k / 60
                                                                                             for k in range(61)]]
    return [(x, y + tip), *arc]


RAIN = [(1, 0.97), (3, 0.86), (6, 0.65)]        # width as a ball in mm, height divided by width


def rain(d, ratio, flat=0.75):
    """The outline of a raindrop in mm around its middle: two half ellipses, the lower one flatter. The volume is that of the ball."""
    a = d / 2 * ratio ** (-1 / 3)
    up = 2 * a * ratio / (1 + flat)
    low = flat * up
    assert abs(2 / 3 * math.pi * a * a * (up + low) - math.pi / 6 * d ** 3) < 1e-9
    down = 3 / 8 * (up - low)                      # the middle of the volume comes to zero
    return [(a * math.cos(t), -down + (up if math.sin(t) > 0 else low) * math.sin(t)) for t in [math.pi * k / 60 for k in range(120)]]


def water(t):
    """The surface tension of water in mN/m at t °C, the formula of IAPWS."""
    tau = 1 - (t + 273.15) / 647.096
    return 235.8 * tau ** 1.256 * (1 - 0.625 * tau)


def table(*path):
    """A CSV file of data/P8 as a list of rows."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    with open(os.path.join(root, "data", "P8", *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


assert abs(water(25) - 71.97) < 0.02 and abs(LC - 2.713) < 0.002
