"""Shared by the figures of M3, Chapter 9: indices, one face, a stack of faces, thin films, free electrons, round pores, and the drawn things of the chapter.

    face(1.523)                       the share that one face against air throws back, eq:lum-face
    stack(20, face(1.56))             what passes twenty faces, eq:lum-stack
    film([(2.0, 40)], 0.55, 1, 1.5)   (R, T) of thin layers, each with its index and its thickness in nm, for light that falls straight
    drude(1e27, 0.55)                 the index of a clear conductor with so many free electrons in a cubic metre
    pore(0.55, 400)                   what goes straight through 1 mm of aluminium oxide with one thousandth of pores 400 nm wide

The indices are those of the table in Section 9.1 (polyanskiy2024), the constants of silica are those of data/M3/glass-dispersion.
"""

import cmath
import math

from _m3 import (
    BACK,
    CERAMIC,
    CRACK,
    FILL,
    GREY,
    LABEL,
    LINE,
    MAIN,
    MARK,
    METAL,
    POLYMER,
    PULL,
    RIGHT,
    STEEL,
    WRONG,
    arrow,
    cross,
    curve,
    dot,
    hook,
    line,
    mark,
    page,
    panel,
    plot,
    powers,
    rect,
    ring,
    root,
    says,
    tint,
    under,
    words,
)

import numpy as np
from chb.figlib import FULL, figure

INDEX = {"ice": 1.310, "water": 1.333, "magnesium fluoride": 1.378, "fused silica": 1.458, "window glass": 1.523, "table salt": 1.544, "sapphire": 1.768,
         "zinc oxide": 2.003, "diamond": 2.417, "rutile": 2.613, "silicon": 3.97}
FIBRE, OIL, WATER = 1.56, 1.47, 1.333                     # cellulose (yang2022cellulose), olive oil (chahdoura2023), water
SILICA = ((0.6961663, 0.4079426, 0.8974794), (0.0684043, 0.1162414, 9.896161))
WINDOW = (1.5333, 1.5253, 1.5208)                         # window glass at 436, 546 and 656 nm
GLASS, WET, NIGHT, PAPER = "#CFE6EE", "#7DB7D9", "#1F2937", "#E9D9B8"
SUN, OILY, WARM = "#F5B700", "#E3B23C", "#C2410C"
BLUE, GREEN, RED, VIOLET, YELLOW = "#1D4ED8", "#15803D", "#BE123C", "#6D28D9", "#CA8A04"
ELECTRON = "#1D4ED8"


def face(a, b=1.0):
    return ((a - b) / (a + b)) ** 2


def stack(n, r):
    return 1 / (1 + n * r / (1 - r))


def silica(w):
    """The index of fused silica at the wavelength w in micrometres."""
    return math.sqrt(1 + sum(b * w * w / (w * w - k * k) for b, k in zip(*SILICA, strict=True)))


def bend(angle, a, b):
    """The angle in degrees behind the face, or None when the light does not pass."""
    s = a * math.sin(math.radians(angle)) / b
    return math.degrees(math.asin(s)) if abs(s) <= 1 else None


assert [round(100 * face(INDEX[k]), 1) for k in ("water", "window glass", "table salt", "sapphire", "diamond", "silicon")] == [2.0, 4.3, 4.6, 7.7, 17.2, 35.7]
assert [round(stack(20, face(FIBRE, m)), 2) for m in (1, WATER, OIL)] == [0.50, 0.89, 0.98]
assert (round(silica(0.4358), 4), round(silica(0.6563), 4)) == (1.4667, 1.4564)
assert round(bend(45, 1, 1.523), 1) == 27.7 and round(bend(30, 1.523, 1), 1) == 49.6 and bend(60, 1.523, 1) is None


def film(layers, w, n0=1.0, ns=1.0):
    """(R, T) for light of the wavelength w in micrometres that falls straight on layers (index, nm) between the media n0 and ns."""
    a, b, p, q = 1, 0, 0, 1
    for n, d in layers:
        x = 2 * math.pi * n * d / (1000 * w)
        co, si = cmath.cos(x), cmath.sin(x)
        a, b, p, q = a * co - b * 1j * si * n, -a * 1j * si / n + b * co, p * co - q * 1j * si * n, -p * 1j * si / n + q * co
    e, h = a + b * ns, p + q * ns
    r = (n0 * e - h) / (n0 * e + h)
    return abs(r) ** 2, complex(ns).real / n0 * abs(2 * n0 / (n0 * e + h)) ** 2


E_, ME, E0, C0 = 1.602176634e-19, 9.1093837e-31, 8.8541878128e-12, 299792458.0
MASS, BOUND, MOVE = 0.35, 4.0, 30e-4                       # chosen: mass of the electron, share of the bound ones, mobility in m2/(V s)


def mirror(n):
    """The edge of the mirror in micrometres, eq:lum-mirror-edge."""
    return 1e6 * 2 * math.pi * C0 * math.sqrt(E0 * BOUND * MASS * ME / (n * E_**2))


def drude(n, w):
    om = 2 * math.pi * C0 / (w * 1e-6)
    return cmath.sqrt(BOUND - n * E_**2 / (E0 * MASS * ME) / (om * om + 1j * om * E_ / (MOVE * MASS * ME)))


def through(n, w, thick=150):
    """What passes a film of a clear conductor on glass."""
    return film([(drude(n, w), thick)], w, 1.0, 1.5)[1]


assert [round(mirror(n), 2) for n in (1e27, 1e26, 3e27)] == [1.25, 3.95, 0.72]


def _qext(x, m):
    """The scattering of a ball by the series of Mie: x is the girth over the wavelength outside, m the index inside over the one outside."""
    top = int(x + 4 * x ** (1 / 3) + 4)
    far = int(max(top, abs(m * x)) + 16)
    d = [0.0] * (far + 1)
    for n in range(far, 0, -1):
        d[n - 1] = n / (m * x) - 1 / (d[n] + n / (m * x))
    p0, p1, c0, c1, q = math.cos(x), math.sin(x), -math.sin(x), math.cos(x), 0.0
    k1 = complex(p1, -c1)
    for n in range(1, top + 1):
        p, s = (2 * n - 1) * p1 / x - p0, (2 * n - 1) * c1 / x - c0
        k = complex(p, -s)
        u, v = d[n] / m + n / x, d[n] * m + n / x
        q += (2 * n + 1) * ((u * p - p1) / (u * k - k1) + (v * p - p1) / (v * k - k1)).real
        p0, p1, c0, c1, k1 = p1, p, c1, s, k
    return 2 / x**2 * q


ALUMINA = {0.45: 1.7794, 0.55: 1.7704, 0.65: 1.7651}


def pore(w, wide, share=1e-3, mm=1.0):
    n = ALUMINA[w]
    return math.exp(-1.5 * share * _qext(math.pi * wide * n / (1000 * w), 1 / n) / (wide * 1e-9) * mm * 1e-3)


assert [round(pore(0.55, v), 2) for v in (20, 50, 5000)] == [0.97, 0.69, 0.53] and pore(0.55, 400) < 1e-3


def visible(nm):
    """About the colour of a visible wavelength on a screen, as in figs/P5/_p5.py."""
    for a, b, first, last in ((380, 440, (0.45, 0, 0.75), (0.2, 0.1, 0.95)), (440, 490, (0.2, 0.1, 0.95), (0, 0.55, 0.8)),
                              (490, 530, (0, 0.55, 0.8), (0, 0.62, 0.15)), (530, 580, (0, 0.62, 0.15), (0.8, 0.72, 0)),
                              (580, 620, (0.8, 0.72, 0), (0.9, 0.38, 0)), (620, 780, (0.9, 0.38, 0), (0.62, 0, 0))):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(255 * (p + t * (q - p))):02X}" for p, q in zip(first, last, strict=True))
    raise ValueError(f"{nm} nm is not visible")


def rainbow(c, x_of, y0, y1, a=400, b=700, step=5, pale=0.0):
    """The strip of visible light. x_of gives the place of a wavelength in nm."""
    for nm in range(a, b, step):
        ink = visible(nm + step / 2)
        p, q = x_of(nm), x_of(nm + step)
        c.polygon([(p, y0), (q + 0.01, y0), (q + 0.01, y1), (p, y1)], color=None, fill=tint(ink, pale) if pale else ink, layer=BACK)


def ray(c, pts, colour=SUN, width=1.8, tip=True, dash="solid"):
    """A ray of light through the points, with its arrow at the end."""
    c.path(pts, color=colour, width=width, arrow="->" if tip else None, dash=dash, layer=MARK)


def to(p, angle, length):
    """The point at the distance `length` from p in the direction `angle` in degrees."""
    a = math.radians(angle)
    return p[0] + length * math.cos(a), p[1] + length * math.sin(a)


def bag(c, x, y, w, h, paper, edge, spot=None, rim=None):
    """A paper bag with a cut edge at the top and its lower left corner at (x, y), and a spot of fat."""
    n = 14
    top = [(x + w - w * i / n, y + h - (0.12 if i % 2 else 0)) for i in range(n + 1)]
    c.polygon([(x, y), (x + w, y), *top], color=edge, width=1.0, fill=paper, layer=FILL)
    for u in (0.13, 0.87):
        c.segment((x + u * w, y), (x + u * w, y + h - 0.1), color=edge, width=0.6, layer=FILL)
    c.segment((x, y + 0.16 * h), (x + w, y + 0.16 * h), color=edge, width=0.6, layer=FILL)
    if spot:
        c.polygon(blob(x + 0.52 * w, y + 0.52 * h, 0.27 * w, 0.17 * h, 3), color=rim or edge, width=0.6, fill=spot, layer=FILL)


def blob(x, y, a, b, seed=1, n=60, rough=0.09):
    g = np.random.default_rng(seed)
    k = [(j, rough * g.normal(), g.uniform(0, 6.28)) for j in (2, 3, 4)]
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + sum(s * math.cos(j * t + f) for j, s, f in k)
        out.append((x + a * r * math.cos(t), y + b * r * math.sin(t)))
    return out


def grains(x0, y0, x1, y1, size, seed=2, shake=0.3):
    """The cells of a polygon pattern: grains that fill a rectangle, as lists of corners."""
    g = np.random.default_rng(seed)
    nx, ny = max(1, round((x1 - x0) / size)), max(1, round((y1 - y0) / (0.87 * size)))
    pts = []
    for j in range(-2, ny + 2):
        for i in range(-2, nx + 2):
            pts.append((x0 + (i + 0.5 + 0.5 * (j % 2)) * (x1 - x0) / nx + shake * size * g.uniform(-1, 1),
                        y0 + (j + 0.5) * (y1 - y0) / ny + shake * size * g.uniform(-1, 1)))
    out = []
    for k, (px, py) in enumerate(pts):
        cell = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for m, (qx, qy) in enumerate(pts):
            if m == k or (px - qx) ** 2 + (py - qy) ** 2 > (4 * size) ** 2 or not cell:
                continue
            u, v = qx - px, qy - py
            s = (qx * qx + qy * qy - px * px - py * py) / 2
            new = []
            for (ax, ay), (bx, by) in zip(cell, cell[1:] + cell[:1], strict=True):
                da, db = u * ax + v * ay - s, u * bx + v * by - s
                if da <= 0:
                    new.append((ax, ay))
                if (da < 0 < db) or (db < 0 < da):
                    t = da / (da - db)
                    new.append((ax + t * (bx - ax), ay + t * (by - ay)))
            cell = new
        if len(cell) > 2:
            out.append(cell)
    return out


def shrink(cell, by):
    """The same corners, moved towards the middle by the share `by`, so that a gap is left around the grain."""
    mx, my = sum(p[0] for p in cell) / len(cell), sum(p[1] for p in cell) / len(cell)
    return [(mx + (1 - by) * (a - mx), my + (1 - by) * (b - my)) for a, b in cell]


