"""Shared by the figures of T1, Chapter 9: heats of hot gases, the smoke of methane, curves, levels of enthalpy, a house and a
boiler. The heats come from the equations of Shomate in the NIST Chemistry WebBook, and an `assert` compares each printed number
of the chapter that a figure uses. All in centimetres, degrees Celsius and kilojoules."""

import math

from _t1 import BACK, ENERGY, FIBRE, FILL, GONE, GREY, LINE, MAIN, MARK, MASS, ROUND, SUGAR, WATER, arrow, dotted_box, page, tint, words
from _t1_08 import METAL, PALE, cross, dot, flame, panel, plot, rect, steam, thermometer
from _t1_ideas import box, link
from _t1_numbers import LOOP, p_star
from _t1_sankey import Bands

from chb.figlib import FULL, figure

SMOKE = GONE                                  # what goes out by the chimney leaves for good
DROPS = WATER

# ------------------------------------------------------------------------------------------ heats of gases, from 25 degrees Celsius
# (up to this temperature in kelvin, A, B, C, D, E, F, H) of the NIST Chemistry WebBook
SHOMATE = {
    "CO2": ((1200, 24.99735, 55.18696, -33.69137, 7.948387, -0.136638), (6000, 58.16639, 2.720074, -0.492289, 0.038844, -6.447293)),
    "H2O": ((1700, 30.092, 6.832514, 6.793435, -2.53448, 0.082139), (6000, 41.96426, 8.622053, -1.49978, 0.098119, -11.15764)),
    "N2": ((500, 28.98641, 1.853978, -9.647459, 16.63537, 0.000117), (2000, 19.50583, 19.88705, -8.598535, 1.369784, 0.527601),
           (6000, 35.51872, 1.128728, -0.196103, 0.014662, -4.55376)),
    "O2": ((700, 31.32234, -20.23531, 57.86644, -36.50624, -0.007374), (2000, 30.03235, 8.772972, -3.988133, 0.788313, -0.741599),
           (6000, 20.91111, 10.72071, -2.020498, 0.146449, 9.245722)),
}
HEIGHT = {"CH4": -74.87, "CO2": -393.52, "H2O": -241.83, "H2O liquid": -285.83, "NH3": -45.90}      # kJ/mol from the elements
LOW = -(HEIGHT["CO2"] + 2 * HEIGHT["H2O"] - HEIGHT["CH4"])                                            # kJ for one mole of methane
WATER_HEAT = 44.0                                                                                     # kJ/mol, vapour to liquid at 25 °C


def _piece(row, a, b):
    """The heat in kJ/mol between two temperatures in kelvin, inside one row of the table."""
    _, p, q, r, s, e = row

    def f(k):
        t = k / 1000
        return p * t + q * t**2 / 2 + r * t**3 / 3 + s * t**4 / 4 - e / t

    return f(b) - f(a)


def gas_heat(gas, celsius):
    """What it takes to warm one mole of a gas from 25 degrees Celsius, in kJ."""
    end, at, out = celsius + 273.15, 298.15, 0.0
    if end < at:
        return _piece(SHOMATE[gas][0], at, end)
    for row in SHOMATE[gas]:
        if at >= end:
            break
        top = min(row[0], end)
        if top > at:
            out += _piece(row, at, top)
            at = top
    return out


def smoke_of(excess):
    """The smoke of one mole of methane with this share of excess air (21 percent of oxygen), in moles."""
    o2 = 2 * (1 + excess)
    return {"CO2": 1.0, "H2O": 2.0, "O2": 2 * excess, "N2": o2 * 79 / 21}


def smoke_heat(excess, celsius):
    """The heat in the smoke of one mole of methane, from 25 degrees Celsius, with the water as a vapour, in kJ."""
    return sum(n * gas_heat(g, celsius) for g, n in smoke_of(excess).items())


def excess_from(oxygen):
    """The excess of air from the share of oxygen in the dry smoke."""
    lo, hi = 0.0, 20.0
    for _ in range(60):
        m = (lo + hi) / 2
        s = smoke_of(m)
        lo, hi = (lo, m) if s["O2"] / (sum(s.values()) - 2) > oxygen else (m, hi)
    return lo


def loss(excess, celsius):
    """What warm smoke takes away, in percent of the lower heating value."""
    return 100 * smoke_heat(excess, celsius) / LOW


def flame_at(excess):
    """The temperature of a flame that loses no heat."""
    lo, hi = 25.0, 4000.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if smoke_heat(excess, m) > LOW else (m, hi)
    return lo


def dew_point(excess, pressure=101.325):
    s = smoke_of(excess)
    p = pressure * s["H2O"] / sum(s.values())
    lo, hi = 1.0, 99.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if p_star(m) > p else (m, hi)
    return lo


def drops(excess, celsius, pressure=101.325):
    """The moles of water that have become liquid when the smoke of one mole of methane is cooled so far."""
    s = smoke_of(excess)
    if celsius >= dew_point(excess, pressure):
        return 0.0
    p = p_star(celsius)
    return max(0.0, 2 - (sum(s.values()) - 2) * p / (pressure - p))


def gain(excess, celsius):
    """What the water of a boiler gets, in percent of the lower heating value, without the walls."""
    return 100 - loss(excess, celsius) + 100 * drops(excess, celsius) * WATER_HEAT / LOW


assert round(LOW, 1) == 802.3
assert [round(loss(0.2, t), 1) for t in (60, 100, 150, 200)] == [1.7, 3.6, 6.0, 8.4]
assert [round(flame_at(e)) for e in (0, 0.2, 0.5, 1)] == [2053, 1796, 1515, 1207]
assert round(dew_point(0.2), 1) == 55.7 and round(drops(0.2, 40), 2) == 1.18 and round(gain(0.2, 40), 1) == 105.8
assert [round(smoke_heat(0, t)) for t in (500, 1000, 1500, 2000)] == [162, 354, 562, 779]


# ------------------------------------------------------------------------------------------ curves and levels
def curve(c, at, f, u0, u1, colour="ink", width=1.6, dash="solid", n=80, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def poly(c, at, pts, colour="ink", width=1.6, dash="solid", layer=MAIN):
    """A line through points that are given in numbers."""
    c.path([at(*p) for p in pts], color=colour, width=width, dash=dash, layer=layer)


def between(c, at, f, g, u0, u1, colour, share=0.72, n=60):
    """The area between two curves."""
    us = [u0 + (u1 - u0) * i / n for i in range(n + 1)]
    c.path([at(u, f(u)) for u in us] + [at(u, g(u)) for u in reversed(us)], closed=True, color=None, fill=tint(colour, share), layer=BACK)


def level(c, x0, x1, y, colour="ink", width=2.2, dash="solid"):
    """A height of enthalpy: a thick level stroke."""
    c.segment((x0, y), (x1, y), color=colour, width=width, dash=dash)


def scale(y0, y1, v0, v1):
    """The function from a number to a height on the page."""
    return lambda v: y0 + (y1 - y0) * (v - v0) / (v1 - v0)


def drop(c, x, y, r=0.08, colour=DROPS):
    """A drop of water."""
    pts = [(x + r * math.sin(a) * (1 - 0.35 * max(0, math.cos(a))), y + r * math.cos(a) * (1.7 if math.cos(a) > 0 else 1)) for a in (2 * math.pi * k / 24 for k in range(24))]
    c.path(pts, closed=True, color=colour, width=0.6, fill=tint(colour, 0.45))


def cloud(c, x, y, puffs, colour=GREY, share=0.86):
    """A cloud of drops from puffs (dx, dy, r). The outline comes first, and the fill covers the inner parts of it."""
    for dx, dy, r in puffs:
        c.circle((x + dx, y + dy), r, color=colour, width=1.4, fill=tint(colour, share), layer=MAIN)
    for dx, dy, r in puffs:
        c.circle((x + dx, y + dy), r - 0.02, color=None, fill=tint(colour, share), layer=MAIN)


def boiler(c, x, y, w=2.0, h=2.3, burning=True):
    """A boiler as a box with a flame in a fire room below and a coil of water over it. (x, y) is the lower left corner.
    Gives the points: top (the chimney), left (gas and air), water in and water out."""
    rect(c, x, y, x + w, y + h, width=1.2, fill=tint(METAL, 0.7))
    rect(c, x + 0.15, y + 0.15, x + w - 0.15, y + h - 0.15, width=0.7, fill="white")
    m = x + w / 2
    if burning:
        for d in (-0.28, 0, 0.28):
            flame(c, m + d * w / 2, y + 0.2, 0.32 * h / 2.3)
    rows = [y + h * k for k in (0.5, 0.62, 0.74, 0.86)]
    pts = [(x + w, rows[0])]
    for i, r in enumerate(rows):
        a, b = (x + w - 0.35, x + 0.35) if i % 2 == 0 else (x + 0.35, x + w - 0.35)
        pts += [(a, r), (b, r)]
    pts.append((x + w, rows[-1]))
    c.path(pts, color=WATER, width=2.0)
    return {"top": (m, y + h), "left": (x, y + 0.45), "in": (x + w, rows[0]), "out": (x + w, rows[-1])}


__all__ = ["BACK", "Bands", "DROPS", "ENERGY", "FIBRE", "FILL", "FULL", "GONE", "GREY", "HEIGHT", "LINE", "LOOP", "LOW", "MAIN", "MARK", "MASS", "METAL", "PALE", "ROUND",
           "SMOKE", "SUGAR", "WATER", "WATER_HEAT", "arrow", "between", "boiler", "box", "cloud", "cross", "curve", "dew_point", "dot", "dotted_box", "drop", "drops",
           "excess_from", "figure", "flame", "flame_at", "gain", "gas_heat", "level", "link", "loss", "math", "p_star", "page", "panel", "plot", "poly",
           "rect", "scale", "smoke_heat", "smoke_of", "steam", "thermometer", "tint", "words"]
