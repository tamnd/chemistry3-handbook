"""Shared by the figures of P7, Chapter 5: the law of Nernst in millivolts, water at each temperature (IAPWS), the cloud with a size,
and the page of Bates and Bower 1954 with the numbers that the chapter predicts from its first row."""

import csv
import math
import os

from _p7 import STRUT
from _p7_01 import ROOT, names
from _p7_numbers import E_CHARGE, EPS_0, K_B, LN10, N_A, heat

from chb.figlib import physics as ph

AG, CU, AGCL, IRON = 799.3, 340.0, 222.34, 769.7        # mV, standard potentials of the chapter at 25 degrees Celsius
G = 1000 * heat()                                       # mV
TEN = G * LN10                                          # mV
SIZE = 0.50                                             # nm


# ------------------------------------------------------------------------------------------ water and its cloud
def permittivity(t):
    """The relative permittivity of water at t degrees Celsius and 1 bar: the short formula of IAPWS 2011."""
    x = (t + 273.15) / 300
    return sum(a * x**b for a, b in ((-43.7527, -0.05), (299.504, -1.47), (-399.364, -2.11), (221.327, -2.31)))


def density(t):
    """The density of water in kg/m^3 at t degrees Celsius and 1 bar: the short formula of IAPWS 2011."""
    k = t + 273.15
    hot, cold = 10 / (593 - k), 10 / (k - 232)
    a = ((4, 6.74458446e3), (5, -2.22521604e5), (7, 1.00231247e8), (8, -1.63552118e9), (9, 8.32299658e9))
    b = ((1, 5.78545292e-3), (2, -1.53195665e-2), (3, 3.11337859e-2), (4, -4.23546241e-2), (5, 3.38713507e-2), (6, -1.19946761e-2))
    return 1 / (461.51805 * 10 / 1e5 * (1.93763157e-2 + sum(q * hot**n for n, q in a) + sum(q * cold**n for n, q in b)))


def constants(t=25.0):
    """(A, B in 1/nm) for ln gamma = -A sqrt(m) / (1 + B a sqrt(m))."""
    k, er = t + 273.15, permittivity(t)
    kappa = math.sqrt(2 * N_A * E_CHARGE**2 * density(t) / (er * EPS_0 * K_B * k))
    return E_CHARGE**2 / (4 * math.pi * er * EPS_0 * K_B * k) * kappa / 2, kappa * 1e-9


assert abs(permittivity(25) - 78.375218) < 1e-5 and abs(density(25) - 997.047013) < 1e-5
assert abs(constants()[0] - 1.175) < 6e-4 and abs(constants()[1] - 3.28) < 6e-3


def ln_gamma(m, t=25.0, a=SIZE):
    """a in nm; a = 0 is the limiting law, and a = None is no cloud at all."""
    if a is None:
        return 0.0
    s = math.sqrt(m)
    return -constants(t)[0] * s / (1 + constants(t)[1] * a * s)


def volts(m, a=SIZE):
    """The cell with one acid at 25 degrees Celsius in mV, with the standard potential 222.34 mV."""
    return AGCL - 2 * G * (math.log(m) + ln_gamma(m, 25, a))


assert [round(volts(0.01, a), 2) for a in (None, 0.5)] == [458.98, 464.16]


# ------------------------------------------------------------------------------------------ the page of 1954
def _table(name):
    with open(os.path.join(ROOT, "data", "P2", "bates-bower-1954", "extract", name + ".csv"), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


WARMTH = (0, 10, 20, 25, 30, 40, 50, 60, 70, 80, 90)
PAGE = {(float(r["m"]), t): 1000 * float(r[f"E{t}"]) for r in _table("table-2") for t in WARMTH}
ROWS = sorted({m for m, _ in PAGE})
ZERO = {int(r["t_C"]): 1000 * float(r["E0_V"]) for r in _table("table-1")}
assert len(PAGE) == 88 and ZERO[25] == AGCL


def predicted(m, t, a=SIZE):
    """The voltage in mV that the first row, the law and the cloud give."""
    top = ROWS[0]
    return PAGE[top, t] + 2000 * heat(t) * (math.log(top / m) + ln_gamma(top, t, a) - ln_gamma(m, t, a))


def errors(a=SIZE):
    """{(molality, temperature): prediction minus paper in mV} for the 77 numbers under the strip."""
    return {(m, t): predicted(m, t, a) - PAGE[m, t] for m in ROWS[1:] for t in WARMTH}


def inside(a=SIZE):
    """How many of the 77 lie within 1 mV."""
    return sum(abs(v) < 1 for v in errors(a).values())


assert inside() == 76 and inside(0) == 29 and inside(None) == 11


# ------------------------------------------------------------------------------------------ a graph with its names
def graph(c, xr, yr, box, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.28, grid=True):
    """A frame with axes and the names of both. xl and yl are the words at the ticks."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    names(c, f, x, y, down=down, up=up)
    return f


def powers(ks):
    """The words at the ticks of a scale in powers of ten."""
    return [f"$10^{{{k}}}$" if k else "1" for k in ks]


def say(c, p, words, pos="right", **kw):
    """Words on one line."""
    kw.setdefault("gap", 2)
    c.text(p, STRUT + words, pos=pos, **kw)


__all__ = ["AG", "AGCL", "CU", "G", "IRON", "PAGE", "ROWS", "SIZE", "TEN", "WARMTH", "ZERO", "constants", "errors", "graph", "heat", "inside", "ln_gamma",
           "permittivity", "powers", "predicted", "say", "volts"]
