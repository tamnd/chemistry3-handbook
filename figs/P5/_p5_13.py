"""Shared by the figures of P5, Chapter 13: the strips of the data set earth-from-space, the light of a warm body, the small model of
the air, the lines of carbon monoxide, and the axes.

The model: one band with even wings (jeevanjee2020), a shadow that grows with the pressure, and the standard atmosphere (noaa1976).
Run the file by itself: it compares the results with the numbers of the text.
"""

import csv
import math
from pathlib import Path

from _p5 import GREY, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, cross, molecule, page, photon, says, tint
from _p5_05 import base, say, side
from _p5_ideas import box, link

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                                      # the width of the page in centimetres
WARM, COOL, BITE = "#9A3412", "#1D4ED8", "#BE123C"
DATA = Path(__file__).resolve().parents[2] / "data"
H_, C_, K_ = 6.62607015e-34, 2.99792458e8, 1.380649e-23
HCK = 100 * H_ * C_ / K_                                             # 1.4388 cm K
BAND, FALL = 667, 11.5                                               # the middle of the bend, and the step of its wings, cm⁻¹


# ------------------------------------------------------------------------------------------------- warm bodies
def warm(nu, T):
    """What one square metre of a black body sends for each cm⁻¹ at nu, in mW, in all directions of a half space."""
    return 2e11 * math.pi * H_ * C_ * C_ * nu ** 3 / math.expm1(HCK * nu / T)


def between(T, a, b, n=60):
    """The light of a black body from a to b cm⁻¹, in W/m² (Simpson)."""
    d = (b - a) / n
    return 1e-3 * d / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * warm(a + i * d, T) for i in range(n + 1))


def body(light, a, b):
    """The temperature of the black body that sends `light` W/m² from a to b cm⁻¹."""
    lo, hi = 100.0, 400.0
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if between(m, a, b) < light else (lo, m)
    return lo


def strips(place):
    """The thirteen strips of one place, from the highest wavenumber down: (a, b, light for each cm⁻¹ in mW, temperature, seen).
    `seen` says that the instrument saw the larger part of the strip. It ends at 15.4 µm."""
    out = []
    with open(DATA / "P5" / "earth-from-space" / "extract" / "strips.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["place"] == place:
                x, y, w = float(r["from_um"]), float(r["to_um"]), float(r["heat_w_m2"])
                a, b = 1e4 / y, 1e4 / x
                out.append((a, b, 1000 * w / (b - a), body(w, a, b), (x + y) / 2 < 15.4))
    return out


# ------------------------------------------------------------------------------------------------- the small model of the air
def day(z):
    """The temperature in K and the pressure in hPa of the standard atmosphere at z km."""
    if z <= 11:
        T = 288.15 - 6.5 * z
        return T, 1013.25 * (T / 288.15) ** 5.25588
    if z <= 20:
        return 216.65, 226.321 * math.exp(-9.80665 * 28.9644 * (z - 11) / 8.314462 / 216.65)
    if z <= 32:
        T = 216.65 + z - 20
        return T, 54.7489 * (T / 216.65) ** -34.1632
    T = 228.65 + 2.8 * (z - 32)
    return T, 8.68019 * (T / 228.65) ** -12.2011


def depth(ppm, off):
    """The optical depth of the whole air, `off` cm⁻¹ away from the middle of the bend."""
    return 1.5 * 110 * math.exp(-abs(off) / FALL) * ppm * 1e-6 * 44.01 / 28.97 * 101325 ** 2 / (2 * 9.81 * 50000)


def edge(ppm):
    """How far from the middle the whole air has the optical depth one, in cm⁻¹."""
    return FALL * math.log(depth(ppm, 0))


def stop(ppm, off):
    """The height of the last stop in km, and its temperature in K."""
    t = depth(ppm, off)
    if t <= 1:
        return 0.0, 288.15
    p, lo, hi = 1013.25 / math.sqrt(t), 0.0, 45.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if day(m)[1] > p else (lo, m)
    return lo, day(lo)[0]


# ------------------------------------------------------------------------------------------------- carbon monoxide
def _lines():
    with open(DATA / "Q1" / "co-lines" / "extract" / "co-lines.csv", encoding="utf-8") as f:
        return {int(r["j_upper"]): float(r["frequency_mhz"]) / 1000 for r in csv.DictReader(f)}


CO = _lines()                                                        # J of the upper level: frequency in GHz
LEVEL = [0.0]                                                        # the height of each level, in K
for _j in range(1, max(CO) + 1):
    LEVEL.append(LEVEL[-1] + 1e9 * H_ * CO[_j] / K_)


def line_light(j, T):
    """The light of the line that falls from j, for a thin cloud: nu⁴ J exp(-E/kT), without a unit."""
    return CO[j] ** 4 * j * math.exp(-LEVEL[j] / T)


def crowd(T, top=7):
    """How many of one hundred molecules are on each of the first levels."""
    n = [(2 * j + 1) * math.exp(-2.7660 * j * (j + 1) / T) for j in range(80)]
    return [100 * x / sum(n) for x in n[:top]]


# ------------------------------------------------------------------------------------------------- drawing
def hatch(c, x0, y0, x1, y1, d=0.2, colour="muted"):
    """Slanted lines in a box, for what is calculated and not measured."""
    s = x0 - (y1 - y0) + d / 2
    while s < x1:
        a, b = max(s, x0), min(s + y1 - y0, x1)
        if b - a > 0.02:
            c.segment((a, y0 + a - s), (b, y0 + b - s), color=colour, width=0.45, layer=BACK)
        s += d


def steps(c, f, rows, colour=COOL, width=1.3):
    """The strips as steps from the lower axis. A strip that was not seen is hatched."""
    low = f.yr[0]
    for a, b, w, _, seen in rows:
        p, q = f(max(a, f.xr[0]), low), f(min(b, f.xr[1]), w)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], color=colour, width=width if seen else 0.8, fill=tint(colour, 0.82) if seen else "white", layer=BACK)
        if not seen:
            hatch(c, p[0], p[1], q[0], q[1])


def bodies(c, f, temps, names=None, at=None, width=0.8, dash="solid", colour="mutedtext"):
    """The curves of warm bodies, each with its name at the wavenumber `at`."""
    for T in temps:
        a, b = f.xr
        c.path([f(a + (b - a) * k / 160, warm(a + (b - a) * k / 160, T)) for k in range(161)], color=colour, width=width, dash=dash)
        if names:
            say(c, *(f(at, warm(at, T)) + (0.05, 0.12)), f"{T} K", color="mutedtext", size="footnotesize")


def thermometer(c, f, rows, colour=COOL, r=0.075, bars=True):
    """The strips as temperatures: a bar over the width of the strip and a point, open when it was not seen."""
    for a, b, _, T, seen in rows:
        if bars:
            c.segment(f(max(a, f.xr[0]), T), f(min(b, f.xr[1]), T), color=colour, width=1.0)
        c.circle(f((a + b) / 2, T), r, color=colour, width=0.9, fill=colour if seen else "white", layer=MARK)


def co2(c, x, y, s=1.0, bend=0.0):
    """A small molecule of carbon dioxide."""
    d = 0.3 * s
    for k in (-1, 1):
        c.segment((x, y - bend), (x + k * d, y + bend), color=GREY, width=1.6 * s)
        c.circle((x + k * d, y + bend), 0.13 * s, color="ink", width=0.5, fill=tint("#BE123C", 0.6), layer=MARK)
    c.circle((x, y - bend), 0.12 * s, color="ink", width=0.5, fill="#4B5563", layer=MARK)


def pair(c, x, y, angle=0.0, colour=COOL, s=1.0):
    """A small molecule of two equal atoms."""
    u = (0.1 * s * math.cos(math.radians(angle)), 0.1 * s * math.sin(math.radians(angle)))
    for k in (-1, 1):
        c.circle((x + k * u[0], y + k * u[1]), 0.115 * s, color=colour, width=0.5, fill=tint(colour, 0.7), layer=MARK)


def check():
    land = strips("land")
    for r, want in zip(land, (270.5, 280.7, 264.3, 282.5, 283.0, 282.6, 274.8, 239.8, 226.8, 225.6, 245.1, 265.8, 275.1), strict=True):
        assert abs(r[3] - want) < 0.06, (r[3], want)
    assert [r[4] for r in land] == [True] * 9 + [False] * 4
    assert abs(depth(420, 0) - 1102) < 2 and abs(edge(280) - 75.9) < 0.1 and abs(edge(560) - 83.9) < 0.1
    assert [round(stop(420, 60)[k]) for k in (0, 1)] == [7, 243] and round(stop(420, 0)[1]) == 220
    assert round(line_light(2, 15) / line_light(1, 15), 1) == 15.3
    assert [round(x) for x in crowd(15, 4)] == [17, 36, 29, 13]


if __name__ == "__main__":
    check()
    print([round(r[3], 1) for r in strips("land")], [round(r[3], 1) for r in strips("cold")], [round(r[3], 1) for r in strips("plateau")])

__all__ = ["BACK", "BAND", "BITE", "CO", "COOL", "FALL", "FULL", "Frame", "GREY", "LEVEL", "LOST", "MARK", "RIGHT", "SHAKE", "STRUT", "TURN", "W", "WARM", "WRONG",
           "base", "between", "bodies", "body", "box", "co2", "cross", "crowd", "day", "depth", "edge", "figure", "hatch", "line_light", "link", "math", "molecule", "page",
           "pair", "photon", "say", "says", "side", "steps", "stop", "strips", "thermometer", "tint", "warm"]
