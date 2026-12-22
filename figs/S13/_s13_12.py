"""Shared by the figures of S13, Chapter 12: the half-lives, runs of chance, balls that decay, isotope signs and the times on a scale.

HALF has the half-lives from the Live Chart of Nuclides of the IAEA, read as single values on 2026-12-22 and 2026-12-23.
Each run of chance comes from a program with a fixed start number, so that the picture is the same each time, and the caption says that
a program made it.
"""

import math
import random

from chb.figlib import school, tint

from _s13 import ELECTRON, NEUTRON, PROTON, neutron, nucleus, places, proton

MIN, HOUR, DAY = 60.0, 3600.0, 86400.0
YEAR = 365.2422 * DAY
HALF = {                                # seconds
    "Og-294": 0.58e-3, "Lv-290": 8.3e-3, "Fl-286": 0.166, "Cn-282": 0.96e-3, "Rn-220": 55.6, "Fr-223": 22.00 * MIN, "F-18": 109.77 * MIN,
    "Rn-222": 3.8235 * DAY, "I-131": 8.0252 * DAY, "Po-210": 138.376 * DAY, "H-3": 12.32 * YEAR, "Ac-227": 21.772 * YEAR,
    "Cs-137": 30.08 * YEAR, "Ra-226": 1600 * YEAR, "C-14": 5700 * YEAR, "K-40": 1.248e9 * YEAR, "U-235": 7.04e8 * YEAR,
    "U-238": 4.468e9 * YEAR, "Th-232": 1.40e10 * YEAR,
}
ALPHA, BETA, GAMMA = "#B45309", ELECTRON, "#6D28D9"
LIVE, GONE = "#0D9488", "#9CA3AF"


def left(t, half):
    """The share that is left after the time t."""
    return 0.5 ** (t / half)


def run(n, times, half=1.0, seed=12):
    """One run of chance: each of n atoms gets the time of its decay. Gives, for each time, the list of the atoms still there."""
    dice = random.Random(seed)
    end = [-half * math.log2(1.0 - dice.random()) for _ in range(n)]
    return [[k for k in range(n) if end[k] > t] for t in times]


def atom(c, x, y, r=0.17, live=True):
    """An atom as one ball: full while it is there, an empty ring with a dot when it has decayed."""
    if live:
        c.circle((x, y), r, fill=LIVE, color=LIVE, width=0.6)
    else:
        c.circle((x, y), r, fill="white", color=GONE, width=0.9)
        c.circle((x, y), 0.22 * r, fill=GONE, color=GONE, width=0.3)


def alpha(c, x, y, r=0.17):
    """An alpha particle: two protons and two neutrons in a tight square."""
    d = 0.97 * r
    proton(c, x - d, y + d, r)
    neutron(c, x + d, y + d, r)
    neutron(c, x - d, y - d, r)
    proton(c, x + d, y - d, r)


def heap(c, x, y, protons, neutrons, r):
    """A nucleus of balls that are too small for a plus: the right counts, red and grey. Gives the radius of the heap."""
    at = places(protons + neutrons, r)
    red = set(sorted(range(len(at)), key=lambda k: (k * 0.618034) % 1)[:protons])
    for k, (u, v) in enumerate(at):
        c.circle((x + u, y + v), r, n=24, fill=PROTON if k in red else NEUTRON, color="white", width=0.3)
    return max(math.hypot(u, v) for u, v in at) + r


def ray(c, p, q, colour=GAMMA, waves=6, width=1.1, amp=0.09):
    """A gamma ray as a small wave with a tip, from p to q."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u, v = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    tail = 1 - 0.3 / d                  # the last part is straight, so that the tip points along the ray
    pts = []
    for k in range(401):
        s = k / 400
        a = amp * math.sin(2 * math.pi * waves * min(1, s / tail)) if s < tail else 0
        pts.append((p[0] + s * d * u - a * v, p[1] + s * d * v + a * u))
    c.path(pts, color=colour, width=width, arrow="->")


def nuclide(symbol, a, z=None):
    """The sign of a nucleus as math: the mass number up, the proton number down when it is wanted."""
    low = "" if z is None else f"_{{{z}}}"
    return rf"{{}}^{{{a}}}{low}\mathrm{{{symbol}}}"


def frame(c, x0, y0, x1, y1, colour="muted", fill=None, width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=fill)


assert abs(left(HOUR, HALF["Fr-223"]) - 0.151) < 0.0005 and abs(left(3 * HOUR, HALF["Fr-223"]) - 0.0034) < 0.0001

def apples(c, source):
    """Two apples: a source shines on the left one, or it is gone; dust with its own radiation lies on the right one."""
    left_x, right_x, y, w = 3.4, 10.0, 2.55, 2.5
    school.apple(c, (left_x, y), w, color="#BE123C")
    school.apple(c, (right_x, y), w, color="#BE123C")
    if source:
        c.path([(left_x - 0.7, 6.1), (left_x + 0.7, 6.1), (left_x + 0.5, 5.35), (left_x - 0.5, 5.35)], closed=True, color="ink", width=0.9, fill="#94A3B8")
        c.circle((left_x, 5.35), 0.17, color="ink", width=0.7, fill="#CA8A04")
        c.text((left_x + 1.0, 5.8), "the source", pos="right")
        for u, v in ((-0.75, -1.1), (0.0, 0.0), (0.75, 1.1)):
            ray(c, (left_x + 0.18 * u, 5.1), (left_x + 1.7 * u, 1.0 + 0.2 * abs(v)), GAMMA, waves=10, amp=0.08)
        c.text((left_x, 0.35), "irradiation")
    else:
        c.text((left_x, 5.5), "the source is gone")
        c.text((left_x, 0.35), "nothing goes on")
    dice = random.Random(5)
    for k in range(11):
        a = math.radians(155 - 13 * k)
        q = 0.93 + 0.05 * dice.random()
        px, py = right_x + q * 0.5 * w * math.cos(a), y + 0.9 * q * 0.5 * w * math.sin(a) - (0.17 if 3 < k < 7 else 0.0)
        if k % 2 == 0:
            ray(c, (px, py), (px + 0.95 * math.cos(a), py + 0.95 * math.sin(a)), GAMMA, waves=3, amp=0.07, width=0.9)
        c.circle((px, py), 0.085, color="ink", fill="#1F2937", width=0.3)
    c.text((right_x, 5.5), "radioactive dust")
    c.text((right_x, 0.35), "contamination" if source else "it goes on")


def person(c, x, y, h, fill="white", color="ink", width=1.0, inside=None):
    """A person from the front, of height h, with the middle of the feet at (x, y). With inside=(n, seed) gives n places
    in the body that look scattered."""
    k = h / 10
    half = [(0.0, 8.45), (0.45, 8.45), (0.55, 8.1), (1.45, 7.8), (1.75, 7.2), (2.15, 4.6), (1.75, 4.45), (1.2, 6.6), (1.15, 4.7), (1.05, 0.15), (0.3, 0.15), (0.2, 4.2), (0.0, 4.35)]
    body = [(x + k * u, y + k * v) for u, v in half] + [(x - k * u, y + k * v) for u, v in reversed(half)]
    c.path(body, closed=True, color=color, width=width, fill=fill)
    c.circle((x, y + 9.2 * k), 0.75 * k, color=color, width=width, fill=fill)
    if inside is None:
        return []
    n, seed = inside
    dice, out = random.Random(seed), []
    while len(out) < n:
        u, v = dice.uniform(-1.9, 1.9), dice.uniform(0.4, 9.7)
        if (_within(body, x + k * u, y + k * v) or math.hypot(u, v - 9.2) < 0.55) and all(math.hypot(u - a, v - b) > 0.24 for a, b in out):
            out.append((u, v))
    return [(x + k * u, y + k * v) for u, v in out]


def _within(poly, x, y):
    odd = False
    for (a, b), (p, q) in zip(poly, [*poly[1:], poly[0]], strict=True):
        if (b > y) != (q > y) and x < a + (y - b) * (p - a) / (q - b):
            odd = not odd
    return odd


CHAIN = (("U", 146, 92), ("Th", 144, 90), ("Pa", 143, 91), ("U", 142, 92), ("Th", 140, 90), ("Ra", 138, 88), ("Rn", 136, 86))
assert all((n - m, z - y) in ((2, 2), (1, -1)) for (_, n, z), (_, m, y) in zip(CHAIN, CHAIN[1:], strict=False))


def nuclei_map(c, steps, named):
    """A map of nuclei, neutrons to the right and protons up, with the first steps of the way from uranium-238 to radon-222."""
    x0, y0, w, h = 1.6, 1.35, 1.0, 0.86

    def at(n, z):
        return x0 + (n - 135.5) * w, y0 + (z - 85.5) * h

    for k in range(12):
        c.segment(at(135.5 + k, 85.5), at(135.5 + k, 92.5), color="light", width=0.6)
    for k in range(8):
        c.segment(at(135.5, 85.5 + k), at(146.5, 85.5 + k), color="light", width=0.6)
    for n in range(136, 147):
        c.text((at(n, 86)[0], y0 - 0.28), str(n), size="footnotesize")
    for z in range(86, 93):
        c.text((x0 - 0.15, at(136, z)[1]), str(z), pos="left", size="footnotesize")
    c.text((x0 + 5.5 * w, 0.4), "Number of neutrons")
    c.text((x0 - 0.9, y0 + 7 * h + 0.35), "Number of protons", pos="right")
    for k in range(steps):
        (_, n, z), (_, m, y) = CHAIN[k], CHAIN[k + 1]
        p, q = at(n, z), at(m, y)
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        u = (q[0] - p[0]) / d, (q[1] - p[1]) / d
        a, b = (0.44, 0.44) if named else (0.46 if k == 0 else 0.14, 0.14)
        c.arrow((p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), color=ALPHA if n - m == 2 else BETA, width=1.5)
    for k, (s, n, z) in enumerate(CHAIN[: steps + 1]):
        x, y = at(n, z)
        if named or k == 0:
            c.label((x, y), nuclide(s, n + z), pos="center")
        else:
            c.point((x, y), color="ink", r=2.2)


__all__ = ["ALPHA", "BETA", "DAY", "ELECTRON", "GAMMA", "GONE", "HALF", "HOUR", "LIVE", "MIN", "NEUTRON", "PROTON", "YEAR", "alpha", "apples", "atom", "frame",
           "heap", "left", "neutron", "nuclei_map", "nuclide", "nucleus", "person", "proton", "ray", "run", "tint"]
