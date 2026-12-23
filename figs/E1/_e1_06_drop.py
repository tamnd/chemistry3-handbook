"""Shared by two figures of Chapter 6 of E1: a drop of water that lies on a level floor and bends under its own weight.

The surface of the drop follows the equation of Young and Laplace. From the top of the drop, along the arc s in millimetres:
dx/ds = cos f, dz/ds = sin f, df/ds = 2/b + k z - sin f/x, with b the radius at the top and k = density * g / surface tension.
"""

import math

K = 0.998 * 981.0 / 72.7 / 100           # per square millimetre: water at 20 °C, 0.998 g/cm3 and 72.7 mN/m


def outline(b, volume, step=0.01):
    """The half outline of a drop with the radius b at its top, as (x, z, f in radians), until it holds the volume in cubic millimetres."""
    x, z, f, v, pts = 1e-6, 0.0, 1e-6 / b, 0.0, []

    def rate(x, z, f):
        return math.cos(f), math.sin(f), 2 / b + K * z - math.sin(f) / x

    while v < volume and f < math.pi:
        pts.append((x, z, f))
        a = rate(x, z, f)
        m = (x + a[0] * step / 2, z + a[1] * step / 2, f + a[2] * step / 2)
        d = rate(*m)
        v += math.pi * m[0] ** 2 * d[1] * step
        x, z, f = x + d[0] * step, z + d[1] * step, f + d[2] * step
    return pts


def lying(theta, volume):
    """Width seen from above, width on the floor, height, and the outline of a drop with the contact angle theta in degrees."""
    low, high = 0.3, 400.0
    for _ in range(40):
        b = math.sqrt(low * high)
        pts = outline(b, volume)
        if math.degrees(pts[-1][2]) > theta:
            low = b
        else:
            high = b
    return 2 * max(p[0] for p in pts), 2 * pts[-1][0], pts[-1][1], pts


def from_above(volume, angles):
    """The width seen from above at each angle."""
    return [lying(a, volume)[0] for a in angles]
