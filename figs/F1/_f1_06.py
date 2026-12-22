"""Shared by the figures of F1, Chapter 6: the colours of the chapter, a surface in space with its cuts, and the numbers of the text.

The gas of the chapter is one mole of an ideal gas. Its pressure p = nRT/V is the height of the surface over the map of T and V.
Each number that the text gives for it is checked here with an `assert`.
"""

import math

import numpy as np

from chb.figlib import BACK, tint
from chb.figlib.space import Camera

# The colours of the chapter. All have 4:1 or more on white. A slope has one colour in every figure, after what is held.
SURF = "#4C7391"         # the surface and its lines; grey-blue
HOLD_V = "#B3471B"       # V is held, T moves; red-brown
HOLD_T = "#0F6868"       # T is held, V moves; green
HOLD_P = "#5B3E8C"       # p is held; violet

R = 0.08314462618        # L bar/(K mol), the exact R of codata2022 in the units of the text
T0, V0 = 300.0, 20.0     # K, L: the point of the section


def p(t, v):
    """The pressure in bar of one mole of ideal gas at t kelvin in v litres."""
    return R * t / v


P0 = p(T0, V0)
assert round(P0, 3) == 1.247
assert [[round(p(t, v), 3) for t in (290, 300, 310)] for v in (18, 20, 22)] == [[1.340, 1.386, 1.432], [1.206, 1.247, 1.289], [1.096, 1.134, 1.172]]
SLOPE_T, SLOPE_V, SLOPE_VT = 1000 * R / V0, -1000 * P0 / V0, 1000 * R / P0    # mbar/K, mbar/L, mL/K
assert (round(SLOPE_T, 2), round(SLOPE_V, 1), round(SLOPE_VT, 1)) == (4.16, -62.4, 66.7)


class Surface:
    """The surface z = f(x, y) over a floor, seen by a camera. `size` is the length of the three edges on the page before the turn."""

    def __init__(self, c, f, xr, yr, zr, size=(4.0, 4.0, 3.0), azimuth=128.0, elevation=26.0):
        self.c, self.f, self.xr, self.yr, self.zr, self.size = c, f, xr, yr, zr, size
        self.cam = Camera(azimuth, elevation)

    def space(self, x, y, z):
        return np.array([s * (v - r[0]) / (r[1] - r[0]) for v, r, s in zip((x, y, z), (self.xr, self.yr, self.zr), self.size, strict=True)])

    def at(self, x, y, z=None):
        """The point (x, y, z) on the page; z is the height of the surface when it is not given."""
        return self.cam.project(self.space(x, y, self.f(x, y) if z is None else z))

    def mesh(self, nx=10, ny=10, color=SURF, k=(0.86, 0.5), line=0.45):
        """The tiles from back to front, darker where the surface is higher."""
        xs, ys, tiles = np.linspace(*self.xr, nx + 1), np.linspace(*self.yr, ny + 1), []
        for i in range(nx):
            for j in range(ny):
                ring = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
                mid = self.f((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2)
                share = min(1, max(0, (mid - self.zr[0]) / (self.zr[1] - self.zr[0])))
                depth = sum(float(self.cam.depth(self.space(*q, 0))) for q in ring)
                tiles.append((depth, [self.at(*q) for q in ring], k[0] + (k[1] - k[0]) * share))
        for _, ring, white in sorted(tiles, key=lambda t: t[0]):
            self.c.path(ring, closed=True, fill=tint(color, white), color=color, width=line, layer=BACK)

    def curve(self, points, z=None, **kw):
        """A line through the points (x, y), on the surface or at one height z."""
        self.c.path([self.at(x, y, z) for x, y in points], **kw)

    def floor(self, xticks, yticks, xname, yname, xat=None, yat=None, gap=0.05):
        """The edges of the floor, with the numbers of x along y = yat and those of y along x = xat."""
        (x0, x1), (y0, y1), z = self.xr, self.yr, self.zr[0]
        xat, yat = x0 if xat is None else xat, y0 if yat is None else yat
        self.c.path([self.at(*q, z) for q in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], closed=True, color="muted", width=0.7, layer=BACK)
        out_y = gap * (y1 - y0) * (1 if yat == y1 else -1)
        out_x = gap * (x1 - x0) * (1 if xat == x1 else -1)
        for t in xticks:
            self.c.segment(self.at(t, yat, z), self.at(t, yat + 0.5 * out_y, z), width=0.7)
            self.c.text(self.at(t, yat + 2.0 * out_y, z), f"{t:g}", pos="center", size="footnotesize")
        for t in yticks:
            self.c.segment(self.at(xat, t, z), self.at(xat + 0.5 * out_x, t, z), width=0.7)
            self.c.text(self.at(xat + 2.0 * out_x, t, z), f"{t:g}", pos="center", size="footnotesize")
        self.c.text(self.at((x0 + x1) / 2, yat + 5.6 * out_y, z), xname, pos="center")
        self.c.text(self.at(xat + 5.6 * out_x, (y0 + y1) / 2, z), yname, pos="center")

    def upright(self, x, y, ticks, name, side="left"):
        """The upright axis at the corner (x, y) of the floor."""
        z0, z1 = self.zr
        a, b = self.at(x, y, z0), self.at(x, y, z1)
        s = -1 if side == "left" else 1
        self.c.arrow(a, b + np.array([0, 0.35]), width=0.7)
        for t in ticks:
            q = self.at(x, y, t)
            self.c.segment(q, q + np.array([0.09 * s, 0]), width=0.7)
            self.c.text(q + np.array([0.12 * s, 0]), f"{t:g}", pos=side, size="footnotesize")
        self.c.text(b + np.array([0, 0.42]), name, pos="above", gap=0)


def line(a, b, n=40):
    """n + 1 points on the straight line of the map from a to b."""
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def gas_surface(c, k=(0.86, 0.5), **kw):
    """The surface of the chapter: p of one mole of gas from 200 to 400 K and from 10 to 30 L, with its axes."""
    s = Surface(c, p, (200, 400), (10, 30), (0, 3.5), **kw)
    s.floor((200, 300, 400), (10, 20, 30), "temperature (K)", "volume (L)", xat=200, yat=30)
    s.mesh(k=k)
    s.upright(400, 30, (1, 2, 3), "pressure (bar)")
    return s


assert math.isclose(p(400, 10), 3.3258, rel_tol=1e-4)
