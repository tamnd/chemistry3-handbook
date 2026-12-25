"""Shared by the figures of P7, Chapter 13: the curve of the fuel cell with its three losses, the curves of the hosts, and small parts of a drawn
cell. Currents are in A/cm^2, voltages in volts, resistances in ohm cm^2."""

import math

import numpy as np
from _p7 import ANION, CATION, GREY, METAL, STRUT, WATER, electron, ion, liquid, measured, page, plate, tint
from _p7_01 import names, rows
from _p7_05 import graph, say
from _p7_07 import loads

from chb.figlib import BACK, MARK

REST, FULL_HEAT = 1.18, 1.481                         # V: the cell at rest at 70 degrees Celsius, and the voltage without heat
STEP, WALK, WAY = "accent", "#57606B", "#C2410C"      # the three losses
TINTS = {STEP: 0.55, WALK: 0.6, WAY: 0.5}
LITHIUM, CARBON, OXIDE = "#7C3AED", "#3F3F46", "#1D4ED8"

DOTS = [(j, u / 1000) for j, u in loads()]
assert len(DOTS) == 15 and [round(DOTS[k][1], 3) for k in (0, 12, 14)] == [0.872, 0.655, 0.617]


# ------------------------------------------------------------------------------------------ the fits
def fit(ceiling=None, points=DOTS):
    """(U1, b, R) by least squares; ceiling is the limiting current that somebody has chosen, or None."""
    j, u = (np.array(v) for v in zip(*points, strict=True))
    lack = np.zeros(len(j)) if ceiling is None else -np.log10(1 - j / ceiling)
    a = np.stack([np.ones(len(j)), -np.log10(j) - lack, -j], axis=1)
    return tuple(float(x) for x in np.linalg.lstsq(a, u, rcond=None)[0])


def curve(j, numbers, ceiling=None):
    """The voltage at the current density j."""
    u1, b, r = numbers
    return u1 - b * math.log10(j) - r * j - (0 if ceiling is None else b * math.log10(1 / (1 - j / ceiling)))


def misses(numbers, ceiling=None):
    """Measured minus computed for the fifteen loads, in millivolts."""
    return [1000 * (u - curve(j, numbers, ceiling)) for j, u in DOTS]


def _best():
    """The ceiling with the smallest sum of squares."""
    return min((k / 1000 for k in range(1900, 4000)), key=lambda q: sum(m * m for m in misses(fit(q), q)))


CEILING = _best()
THREE, TWO = fit(CEILING), fit()
assert round(CEILING, 2) == 2.41 and [round(x, 4) for x in THREE] == [0.7514, 0.0843, 0.0343]
assert [round(x, 4) for x in TWO] == [0.7627, 0.0756, 0.0674]
assert round(max(map(abs, misses(THREE, CEILING))), 1) == 3.2 and round(max(map(abs, misses(TWO))), 1) == 4.6


def losses(j):
    """(step, resistance, way) in volts at the current density j, from the fit with three losses."""
    u1, b, r = THREE
    return REST - u1 + b * math.log10(j), r * j, b * math.log10(1 / (1 - j / CEILING))


assert [round(1000 * x) for x in losses(1.801)][:2] == [450, 62]


def block(c, x0, y0, x1, y1, colour, words="", k=None, width=0.6):
    """One loss as a tinted box, with its words inside."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=tint(colour, TINTS.get(colour, 0.6) if k is None else k))
    if words:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), STRUT + words)


# ------------------------------------------------------------------------------------------ the hosts
def _hosts():
    out = {}
    for r in rows("host-voltages", "curves"):
        out.setdefault((r["host"], r["way"]), []).append((float(r["share"]), float(r["voltage_V"])))
    return out


HOSTS = _hosts()


def volts(host, share, way="in"):
    """The measured voltage of a host against lithium metal, on a straight line between two readings."""
    xs, us = zip(*HOSTS[host, way], strict=True)
    return float(np.interp(share, xs, us))


assert [round(volts("NMC111", x), 3) for x in (0.1, 0.5, 0.9)] == [4.149, 3.805, 3.649]
assert [round(volts("graphite", x), 3) for x in (0.1, 0.5, 0.9)] == [0.190, 0.100, 0.061]


# ------------------------------------------------------------------------------------------ parts of a drawn cell
def bead(c, x, y, r=0.13, colour=LITHIUM, light=False):
    """One lithium as a small ball."""
    c.circle((x, y), r, color=colour, width=0.7, fill=tint(colour, 0.75) if light else tint(colour, 0.25), layer=MARK)


def box(c, x0, y0, x1, y1, colour="ink", fill=None, width=0.8, layer=None):
    """A rectangle."""
    kw = {} if layer is None else {"layer": layer}
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, **kw)


def lamp(c, x, y, r=0.28):
    """A lamp in a wire."""
    c.circle((x, y), r, width=0.9, fill="white", layer=MARK)
    d = r * math.sqrt(0.5)
    for s in (-1, 1):
        c.segment((x - d, y - s * d), (x + d, y + s * d), width=0.9, layer=MARK)


__all__ = ["ANION", "BACK", "CARBON", "CATION", "CEILING", "DOTS", "FULL_HEAT", "GREY", "HOSTS", "LITHIUM", "MARK", "METAL", "OXIDE", "REST", "STEP", "STRUT", "THREE",
           "TINTS", "TWO", "WALK", "WATER", "WAY", "bead", "block", "box", "curve", "electron", "fit", "graph", "ion", "lamp", "liquid", "losses", "measured", "misses", "names",
           "page", "plate", "rows", "say", "tint", "volts"]
