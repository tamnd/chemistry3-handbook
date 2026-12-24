"""Shared by the figures of P7, Chapter 3: the cloud of an ion in numbers (nm and mol/kg), the tables of the chapter, a haze whose
shade follows the mean charge, and moments of an ion that are thrown with a fixed start."""

import csv
import math
import os

from _p7 import ANION, tint
from _p7_01 import ROOT, names
from _p7_numbers import E_CHARGE, EPS_0, EPS_R, K_B, N_A, RHO, T, cloud, heat

from chb.figlib import BACK

REACH = 1e9 * E_CHARGE**2 / (4 * math.pi * EPS_R * EPS_0 * K_B * T)      # nm, the reach of a single charge
assert round(REACH, 3) == 0.715


def thick(i_m):
    """The Debye length in nm."""
    return 1e9 * cloud(i_m)


assert [round(thick(i), 2) for i in (1e-4, 1e-3, 1e-2, 0.1)] == [30.45, 9.63, 3.04, 0.96]


def bend(r, lam, z=1):
    """e phi / kT at the distance r (nm) from an ion with z charges."""
    return z * REACH / r * math.exp(-r / lam)


def inside(x):
    """The part of the cloud that lies within x Debye lengths."""
    return 1 - (1 + x) * math.exp(-x)


assert [round(inside(x), 2) for x in (1, 2, 3, 5)] == [0.26, 0.59, 0.80, 0.96]


def gamma(i_m, a=0.0, z=1):
    """The activity coefficient by the law with the size a in nm; a = 0 is the limiting law."""
    return math.exp(-z * z * REACH / (2 * (thick(i_m) + a)))


def davies(i_m, z=1):
    s = math.sqrt(i_m)
    return 10 ** (-0.509 * z * z * (s / (1 + s) - 0.3 * i_m))


assert [round(gamma(0.1, a), 3) for a in (0, 0.5)] == [0.690, 0.783] and round(davies(0.1), 3) == 0.782


def _table(*path):
    with open(os.path.join(ROOT, "data", *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def salt(name):
    """(molality, mean activity coefficient) at 25 degrees Celsius: name is hcl, nacl or kno3 (Hamer and Wu 1972)."""
    return [(float(r["molality_mol_per_kg"]), float(r["gamma"])) for r in _table("A1", "hamer-wu-nacl", "extract", name + ".csv")]


def gaps():
    """(molality, measured voltage minus the law of Nernst with gamma = 1, in mV) for the cell of hydrogen and silver chloride."""
    out = []
    for r in _table("P2", "bates-bower-1954", "extract", "table-2.csv"):
        m, e = float(r["m"]), float(r["E25"])
        out.append((m, 1000 * (e - (0.22234 - 2 * heat() * math.log(m)))))
    return out


assert [round(g, 2) for m, g in gaps() if m in (0.001, 0.01, 0.1)] == [1.79, 5.14, 11.67]


def haze(c, x, y, lam, out=2.6, ink=ANION, start=0.12, a0=0.0, a1=360.0, dark=0.72, steps=26):
    """The mean charge of a cloud in the plane of the page, round (x, y): lam is the Debye length in units of the drawing. The shade
    falls with exp(-r/lam)/r and is nothing at out Debye lengths. start: the shade is even nearer than this. a0 and a1 cut a sector."""
    def s(u):
        return math.sqrt(math.exp(-u) / u)
    top, low = s(start), s(out)
    for k in range(steps):
        u0 = out - (out - start) * k / steps                             # the outer edge of the ring, from outside to inside
        light = 1 - dark * (s(u0 - 0.5 * (out - start) / steps) - low) / (top - low)
        r, fill = u0 * lam, tint(ink, min(1.0, light))
        if a1 - a0 >= 360:
            c.circle((x, y), r, color=None, fill=fill, layer=BACK)
        else:
            arc = [(x + r * math.cos(math.radians(a0 + (a1 - a0) * j / 30)), y + r * math.sin(math.radians(a0 + (a1 - a0) * j / 30)))
                   for j in range(31)]
            c.path([(x, y), *arc], closed=True, color=None, fill=fill, layer=BACK)


def _poisson(rng, mean):
    limit, k, p = math.exp(-mean), 0, rng.random()
    while p > limit:
        k, p = k + 1, p * rng.random()
    return k


def moment(rng, i_m=0.01, out=1.0):
    """One moment of a plus ion in a salt with single charges: the list of (sign, x, y, z) in nm of the ions within out Debye lengths.
    The mean follows the law of the cloud with the straight line of step 3, cut off where it would take more than all."""
    lam, found = thick(i_m), []
    size = out * lam
    mean = 2 * 4 / 3 * math.pi * size**3 * i_m * RHO * N_A * 1e-27       # twice the ions of one kind, and half of them stay
    for sign in (-1, 1):
        for _ in range(_poisson(rng, mean)):
            r = size * rng.random() ** (1 / 3)
            if 2 * rng.random() < 1 - sign * min(1.0, bend(r, lam)):
                w, a = 2 * rng.random() - 1, 2 * math.pi * rng.random()
                q = math.sqrt(1 - w * w)
                found.append((sign, r * q * math.cos(a), r * q * math.sin(a), r * w))
    return found


__all__ = ["REACH", "bend", "davies", "gamma", "gaps", "haze", "inside", "moment", "names", "salt", "thick"]
