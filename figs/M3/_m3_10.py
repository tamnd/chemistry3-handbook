"""The numbers of M3 Chapter 10 and the things that several of its figures draw: a rod in its colours of heat, a hand, a thermometer.

    decay(16.3)                       the length l of the handle of the text in mm, here 52
    handle(150, 16.3)                 the temperature 150 mm from the pan in a rod of 150 mm, here 38 degrees
    jump(45, 0.22, 72, 9.0)           the jump of temperature that a solid stands, here 54 K
    share(0.8, 100, 20)               the share of the heat that a module turns into work, here 0.034

Sources: conductivities Ho, Powell and Liley 1972, Shelton 1934, Munro 1997, Duarte and others 2021, Corning 2015, Schott; expansions
Corruccini and Gniewek 1961. A colour from pale blue to red stands for a temperature, and the number always stands beside it.
"""

import math
from itertools import pairwise

from _m3 import *
from chb.figlib import FULL, figure  # noqa: F401

W = 2.54 * FULL                                        # the width of the page in cm
KB_E, L0 = 86.17333, 2.4430e-8                         # k/e in microvolts per kelvin, the constant of Wiedemann and Franz
COLD, WARM = "#2563EB", "#DC2626"
SKIN, SKINLINE = "#EBC3A0", "#8A5A33"
COPPER = "#B87333"


def mix(a, b, t):
    """The colour that lies the share t of the way from a to b."""
    p, q = [[int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(p, q, strict=True))


def heat(t, cold=20, hot=180):
    """The colour of a temperature between cold and hot."""
    s = min(1, max(0, (t - cold) / (hot - cold)))
    stops = ((0, "#C7DBF7"), (0.25, "#F6E7B2"), (0.6, "#F4A259"), (1, "#D9382E"))
    for (a, p), (b, q) in pairwise(stops):
        if s <= b:
            return mix(p, q, (s - a) / (b - a))
    return stops[-1][1]


def decay(lam, wide=20, thick=4, h=10):
    """The length l in mm for a bar with a cross-section in mm."""
    return 1000 * math.sqrt(lam * wide * thick * 1e-6 / (h * 2 * (wide + thick) * 1e-3))


def handle(x, lam, length=150, pan=180, air=20):
    """The temperature x mm from the pan in a bar of 20 by 4 mm that ends in air."""
    d = decay(lam)
    return air + (pan - air) * math.cosh((length - x) / d) / math.cosh(length / d)


def jump(strength, nu, modulus, growth):
    """MPa, no unit, GPa, millionths for a kelvin."""
    return strength * (1 - nu) / (modulus * 1e3 * growth * 1e-6)


def share(zt, warm, cold):
    """The exact share of a perfect module between two temperatures in degrees Celsius."""
    th, tc = warm + 273.15, cold + 273.15
    r = math.sqrt(1 + zt)
    return (th - tc) / th * (r - 1) / (r + tc / th)


def leg(x):
    """The model of Section 10.5 at 300 K with x times the carriers of the example: microvolts for a kelvin, S/m, W/(m K) and zT."""
    s, k, lam = KB_E * (200 / KB_E - math.log(x)), 1e5 * x, 0.767 + L0 * 1e5 * 300 * x
    return s, k, lam, (s * 1e-6) ** 2 * k * 300 / lam


assert round(decay(16.3)) == 52 and round(handle(150, 16.3)) == 38 and round(handle(150, 401)) == 156
assert round(jump(45, 0.22, 72, 9.0)) == 54 and round(share(0.8, 100, 20), 3) == 0.034 and round(leg(1)[3], 2) == 0.80


def rod(c, x0, x1, y0, y1, f, n=48, edge=LINE):
    """A rod whose colour follows the temperature f(share of the way)."""
    d = (x1 - x0) / n
    for k in range(n):
        col = heat(f((k + 0.5) / n))
        rect(c, x0 + k * d, y0, x0 + (k + 1) * d + 0.005, y1, colour=col, width=0.3, fill=col, layer=FILL)
    rect(c, x0, y0, x1, y1, colour=edge, width=1.0)


def hand(c, x, y, h=0.18):
    """A hand that holds a flat bar at (x, y) from below: four fingers over the bar and an arm that goes down to the right."""
    c.path(soft([(x - 0.62, y - 0.1), (x - 0.62, y - 0.75), (x + 0.1, y - 1.05), (x + 1.75, y - 1.35), (x + 1.95, y - 0.65), (x + 0.75, y - 0.3), (x + 0.62, y - 0.1)], closed=True),
           closed=True, color=SKINLINE, width=1.0, fill=SKIN, layer=FILL)
    for k in range(4):
        c.rounded_rect(x - 0.6 + 0.3 * k, y - 0.28, x - 0.32 + 0.3 * k, y + h + 0.14, 0.1, color=SKINLINE, width=0.9, fill=SKIN, layer=MARK)


def thermometer(c, x, y, share_, word, r=0.17, tall=1.5, colour=WARM, pos="right"):
    """A thermometer with the middle of its bulb at (x, y)."""
    c.rounded_rect(x - 0.09, y, x + 0.09, y + tall, 0.08, color=LINE, width=0.9, fill="#ffffff")
    c.segment((x, y), (x, y + 0.2 + share_ * (tall - 0.35)), color=colour, width=2.6)
    c.circle((x, y), r, fill=colour, color=LINE, width=0.9, layer=MARK)
    words(c, x + (0.22 if pos == "right" else -0.22), y + 0.75 * tall, word, pos=pos, gap=0)


def electron(c, x, y, r=0.13):
    c.circle((x, y), r, fill=tint(PULL, 0.55), color=PULL, width=0.9, layer=MARK)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=PULL, width=1.0, layer=MARK)


def hole(c, x, y, r=0.13):
    """An electron hole: an open ring with a plus sign."""
    c.circle((x, y), r, fill="#ffffff", color=CRACK, width=1.1, layer=MARK)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=CRACK, width=0.9, layer=MARK)
    c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=CRACK, width=0.9, layer=MARK)


def bend(c, x, y, length, curvature, thick, colours, flip=False, n=40):
    """Two strips of the thickness thick (cm), tied together and held at (x, y) at the left. The curvature (1/cm) is positive when the end goes up.
    colours are those of the upper and the lower strip. Gives the place of the free end."""
    mid = []
    for k in range(n + 1):
        s = length * k / n
        a = curvature * s
        p = (x + s, y) if abs(curvature) < 1e-9 else (x + math.sin(a) / curvature, y + (1 - math.cos(a)) / curvature)
        mid.append((p[0], p[1], -math.sin(a), math.cos(a)))
    for side, col in zip((1, -1), colours, strict=True):
        c.path([(p, q) for p, q, _, _ in mid] + [(p + side * thick * u, q + side * thick * v) for p, q, u, v in reversed(mid)],
               closed=True, color=col, width=0.7, fill=tint(col, 0.45), layer=FILL)
    return mid[-1][:2]
