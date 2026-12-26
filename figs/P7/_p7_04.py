"""Shared by the figures of P7, Chapter 4: the flat cloud and the hard layer in numbers (volts, nm, mol/L, uF/cm^2, uC/cm^2), the
curves of the platinum crystal, and the pictures of a border: a metal, an ion with its water, a molecule of water, a flat haze."""

import math

from _p7 import ANION, CATION, METAL, STRUT, WATER, ion, tint
from _p7_01 import names, rows
from _p7_numbers import EPS_0, EPS_R, F, R, T, heat

from chb.figlib import BACK, MARK

HARD = 20.0                                        # uF/cm^2, the hard layer of the chapter
SPEED, AREA = 0.010, 0.08                          # V/s and cm^2, the platinum crystal
ZERO = 0.53                                        # V against hydrogen in the same acid
SHIFT = heat() * math.log(1e4)                     # V, from that ruler to the usual one, for 0.1 mmol/L of acid
assert round(1000 * SHIFT) == 237


# ------------------------------------------------------------------------------------------ the cloud of points
def thick(c):
    """The Debye length in nm for c mol/L of a salt with single charges."""
    return 1e9 * math.sqrt(EPS_R * EPS_0 * R * T / (2 * F**2 * 1000 * c))


def charge(c, phi):
    """The charge of the wall in uC/cm^2 at the potential phi in volts."""
    return 100 * math.sqrt(8 * EPS_R * EPS_0 * R * T * 1000 * c) * math.sinh(phi / (2 * heat()))


def cloud(c, phi=0.0):
    """The capacitance of the cloud in uF/cm^2."""
    return 1e11 * EPS_R * EPS_0 / thick(c) * math.cosh(phi / (2 * heat()))


def fall(phi0, c, x):
    """The potential in volts at x nm behind the inner edge of the cloud."""
    return 4 * heat() * math.atanh(math.tanh(phi0 / (4 * heat())) * math.exp(-x / thick(c)))


assert [round(thick(c), 2) for c in (1e-3, 1e-2, 0.1)] == [9.61, 3.04, 0.96]
assert [round(cloud(c), 1) for c in (1e-4, 1e-3, 1e-2, 0.1)] == [2.3, 7.2, 22.8, 72.2]
assert [round(charge(0.1, p), 1) for p in (0.05, 0.1, 0.2)] == [4.2, 12.7, 90.9]


# ------------------------------------------------------------------------------------------ two in a row
def row(a, b):
    return 1 / (1 / a + 1 / b)


def in_cloud(c, volts, hard=HARD):
    """The part in volts of a voltage across the whole border that lies in the cloud."""
    low, high = 0.0, abs(volts)
    for _ in range(80):
        mid = (low + high) / 2
        low, high = (low, mid) if mid + charge(c, mid) / hard > abs(volts) else (mid, high)
    return math.copysign(low, volts)


def both(c, volts=0.0, hard=HARD):
    """The capacitance of the hard layer and the cloud in a row, in uF/cm^2, at a voltage across both."""
    return row(hard, cloud(c, in_cloud(c, volts, hard)))


assert [round(both(c), 1) for c in (1e-4, 1e-3, 1e-2, 0.1)] == [2.0, 5.3, 10.7, 15.7]
assert round(1000 * in_cloud(0.1, 0.5)) == 80


# ------------------------------------------------------------------------------------------ the platinum crystal
def curve(table, column):
    """(potential in V, current up in nA, current down in nA) every 5 mV, from data/P7/platinum-dip."""
    return [(float(r["E_V"]), float(r["up_" + column]), float(r["down_" + column])) for r in rows("platinum-dip", table)]


def capacitance(table, column):
    """(potential in V, uF/cm^2): half of the difference of the two ways, divided by the speed and the area."""
    return [(e, 1e-3 * (up - down) / 2 / SPEED / AREA) for e, up, down in curve(table, column)]


def at_zero(column):
    """uF/cm^2 at 0.53 V for the sodium set."""
    return next(v for e, v in capacitance("sodium", column) if e == ZERO)


SALT = {"0": 1e-4, "0.1": 2e-4, "0.3": 4e-4, "0.5": 6e-4, "1": 1.1e-3, "5": 5.1e-3}      # added mmol/L: all ions in mol/L
assert [round(at_zero(k) + 1e-6) for k in SALT] == [54, 61, 79, 97, 112, 139]
assert [round(cloud(c), 1) for c in SALT.values()] == [2.3, 3.2, 4.6, 5.6, 7.6, 16.3]


# ------------------------------------------------------------------------------------------ pictures of a border
def metal(c, x0, y0, x1, y1, name=""):
    """A block of metal in a cut."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7, fill=tint(METAL, 0.62))
    if name:
        c.text(((x0 + x1) / 2, y1), STRUT + name, pos="above", gap=1)


def wet_ion(c, x, y, sign, r=0.14, coat=0.3):
    """An ion in its coat of water."""
    ink = CATION if sign > 0 else ANION
    c.circle((x, y), coat, color=ink, width=0.6, fill=tint(WATER, 0.8))
    ion(c, x, y, sign, r)


def plus(c, x, y, r=0.12):
    """A missing electron at the skin of the metal: a ring with a plus sign."""
    c.circle((x, y), r, color="ink", width=0.8, fill="white", layer=MARK)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), width=0.9, layer=MARK)
    c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), width=0.9, layer=MARK)


def water(c, x, y, angle, s=0.3):
    """A molecule of water with its middle at (x, y). angle: the way from the oxygen to the side of the hydrogens, in degrees."""
    for d in (-52.2, 52.2):
        t = math.radians(angle + d)
        p = (x + 0.62 * s * math.cos(t), y + 0.62 * s * math.sin(t))
        c.circle(p, 0.36 * s, color="ink", width=0.5, fill="white", layer=MARK)
    c.circle((x, y), 0.5 * s, color="ink", width=0.5, fill="#C8372D", layer=MARK)


def flat_haze(c, x0, y0, y1, lam, ink=ANION, out=3.2, dark=0.7, steps=40, way=1):
    """A flat haze from the wall at x0 to the right (way=1) or to the left (way=-1): the shade falls with exp(-x/lam)."""
    end = math.exp(-out)
    for k in range(steps):
        a, b = out * lam * k / steps, out * lam * (k + 1) / steps
        shade = dark * (math.exp(-(a + b) / 2 / lam) - end) / (1 - end)
        c.path([(x0 + way * a, y0), (x0 + way * b, y0), (x0 + way * b, y1), (x0 + way * a, y1)], closed=True, color=None,
               fill=tint(ink, 1 - shade), layer=BACK)


__all__ = ["AREA", "HARD", "SALT", "SHIFT", "SPEED", "ZERO", "at_zero", "both", "capacitance", "charge", "cloud", "curve", "fall", "flat_haze", "in_cloud",
           "metal", "names", "plus", "row", "thick", "water", "wet_ion"]
