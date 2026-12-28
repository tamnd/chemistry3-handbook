"""Chapter 12 of M3: the two limits of a pair, sheets of threads at angles, the pull-out of threads, threads in a cut, a pile that hangs over an edge."""

import importlib.util
import math
import random
from pathlib import Path

from _m3 import LINE, rect

from chb.figlib import BACK, FILL, MAIN, tint

RESIN, FIBRE, CARBON, WOOD, PROTEIN = "#8BA888", "#B45309", "#374151", "#A16207", "#15803D"
E1, E2, G12, NU12 = 210.0, 7.3, 5.15, 0.26               # GPa and a pure number: one sheet of carbon threads, chamis1978


def program(folder):
    """The program fetch.py of a data folder of M3."""
    spec = importlib.util.spec_from_file_location("fetch_" + folder.replace("-", "_"), Path(__file__).resolve().parents[2] / "data" / "M3" / folder / "fetch.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def limits(v, f, m=3.0):
    """The upper and the lower limit of the modulus for the share v of the solid with the modulus f in one with the modulus m."""
    return v * f + (1 - v) * m, 1 / (v / f + (1 - v) / m)


def one_sheet(angle):
    """The modulus of one sheet in GPa when the pull turns by this angle in degrees away from the threads."""
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return 1 / (c**4 / E1 + s**4 / E2 + (1 / G12 - 2 * NU12 / E1) * c * c * s * s)


def stack(angles, pull=0.0):
    """The modulus in GPa of a balanced stack of equal sheets, pulled at an angle in its plane (the classical theory of laminates)."""
    d = 1 - NU12**2 * E2 / E1
    a, b, h, g = E1 / d, E2 / d, NU12 * E2 / d, G12
    q = [0.0] * 6
    for t in angles:
        c, s = math.cos(math.radians(t - pull)), math.sin(math.radians(t - pull))
        for i, v in enumerate((
                a * c**4 + 2 * (h + 2 * g) * s * s * c * c + b * s**4, (a + b - 4 * g) * s * s * c * c + h * (s**4 + c**4),
                a * s**4 + 2 * (h + 2 * g) * s * s * c * c + b * c**4, (a - h - 2 * g) * s * c**3 + (h - b + 2 * g) * s**3 * c,
                (a - h - 2 * g) * s**3 * c + (h - b + 2 * g) * s * c**3, (a + b - 2 * h - 2 * g) * s * s * c * c + g * (s**4 + c**4))):
            q[i] += v / len(angles)
    a11, a12, a22, a16, a26, a66 = q
    det = a11 * (a22 * a66 - a26**2) - a12 * (a12 * a66 - a26 * a16) + a16 * (a12 * a26 - a22 * a16)
    return det / (a22 * a66 - a26**2)


def pull_out(tau, length=1.0, share=0.5, strength=3179.0, d=0.0168):
    """What one square metre of crack costs in kJ, for threads across it (MPa and mm). Above the critical length only a part of them slips."""
    lc = strength * d / 2 / tau
    slip = min(length, lc)
    return share * tau * slip**2 / 6 / d * min(1.0, lc / length)


def sag(n, free=150.0, thick=0.1, modulus=3000.0, mass=80e-6, steps=300):
    """[(x, depth)] in mm of a pile of n joined strips that hangs over an edge under its own weight, with large bends counted."""
    w = n * mass * 9.81e-3                               # N for each mm of width and mm of length
    k = modulus * (n * thick) ** 3 / 12

    def run(k0):
        h, t, b, x, y, out = free / steps, 0.0, k0, 0.0, 0.0, [(0.0, 0.0)]
        for i in range(steps):
            m = (t + h / 2 * b, b - h / 2 * w * (free - i * h) * math.cos(t) / k)
            x, y = x + h * math.cos(m[0]), y + h * math.sin(m[0])
            t, b = t + h * m[1], b - h * w * (free - (i + 0.5) * h) * math.cos(m[0]) / k
            out.append((x, y))
        return b, out

    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if run(mid)[0] > 0 else (mid, hi)
    return run((lo + hi) / 2)[1]


def dots(x0, y0, x1, y1, r, share, seed, gap=0.03):
    """Middles of round threads that fill a share of the box and do not touch. They are pushed apart from a random start."""
    dice = random.Random(seed)
    n = round(share * (x1 - x0) * (y1 - y0) / math.pi / r**2)
    p = [[dice.uniform(x0, x1), dice.uniform(y0, y1)] for _ in range(n)]
    w, h, near = x1 - x0, y1 - y0, 2 * r + gap
    for _ in range(900):
        worst = 0.0
        for i in range(n):
            for j in range(i):
                dx, dy = p[i][0] - p[j][0], p[i][1] - p[j][1]
                dx, dy = dx - w * round(dx / w), dy - h * round(dy / h)
                s = math.hypot(dx, dy) or 1e-6
                if s < near:
                    worst = max(worst, near - s)
                    q = 0.52 * (near - s) / s
                    p[i][0], p[i][1], p[j][0], p[j][1] = p[i][0] + q * dx, p[i][1] + q * dy, p[j][0] - q * dx, p[j][1] - q * dy
        if worst < 0.004:
            break
    return [((x - x0) % w + x0, (y - y0) % h + y0) for x, y in p]


def half_round(x, y, r, box):
    """A round thread at (x, y), cut off at the edge of the box."""
    x0, y0, x1, y1 = box
    return [(min(x1, max(x0, x + r * math.cos(math.pi * t / 18))), min(y1, max(y0, y + r * math.sin(math.pi * t / 18)))) for t in range(36)]


def cut(c, box, r, share, seed, colour=FIBRE, ground=RESIN, frame=LINE, gap=0.03):
    """A cut across threads: round threads in a matrix, with those at the edge continued on the other side."""
    x0, y0, x1, y1 = box
    rect(c, x0, y0, x1, y1, colour=frame, width=1.0, fill=tint(ground, 0.55), layer=BACK)
    pts = dots(x0, y0, x1, y1, r, share, seed, gap)
    for x, y in pts:
        for dx in (-(x1 - x0), 0, x1 - x0):
            for dy in (-(y1 - y0), 0, y1 - y0):
                u, v = x + dx, y + dy
                if x0 - 0.98 * r < u < x1 + 0.98 * r and y0 - 0.98 * r < v < y1 + 0.98 * r:
                    c.polygon(half_round(u, v, r, box), fill=tint(colour, 0.35), color=colour, width=0.7, layer=FILL)
    rect(c, x0, y0, x1, y1, colour=frame, width=1.1, layer=MAIN)
    return pts


def thread(c, x0, y0, x1, y1, wide=0.16, colour=FIBRE, share=0.35, layer=MAIN):
    """A straight thread as a slim bar between two points."""
    d = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / d * wide / 2, (x1 - x0) / d * wide / 2
    c.path([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], closed=True, color=colour, width=0.7, fill=tint(colour, share), layer=layer)


def resin(c, x0, y0, x1, y1, colour=RESIN, share=0.55, width=1.0):
    rect(c, x0, y0, x1, y1, colour=LINE, width=width, fill=tint(colour, share), layer=BACK)

