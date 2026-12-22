"""Shared by the figures of P2, Chapter 5: the colours of the chapter and the numbers of the text.

NO2 is always red-brown and N2O4 is always grey, because it has no colour. The way forward is always teal (the accent) and the
way back is always orange. Each number that the text of the chapter gives is checked here with an `assert`.
"""

import math
import random
from pathlib import Path

import yaml

from chb.figlib import BACK, tint
from chb.figlib import chem as ch

NO2 = "#9A3412"                                        # the brown gas
PAIR = "#64748B"                                       # N2O4, which has no colour
BACKWARD = "#C2681C"                                   # the way back
WATER = "#2B6CB0"
R = 8.314462618                                        # J/(mol K)
T0, ZERO_C, ATM = 298.15, 273.15, 1.01325              # K, K, bar
ROOT = Path(__file__).resolve().parents[2]
TABLE = yaml.safe_load((ROOT / "thermo" / "nbs270.yaml").read_text())["species"]    # wagman1968


def of(key, terms):
    """The sum of a value of the table over (coefficient, species); the products count plus and the reactants minus."""
    return sum(n * TABLE[name][key] for n, name in terms)


def constant(terms, t=T0):
    """K at t: from the Gibbs energies of formation at 25 °C, and from there with a constant enthalpy of reaction."""
    at_25 = -1000 * of("dfG", terms) / (R * T0)
    return math.exp(at_25 + 1000 * of("dfH", terms) / R * (1 / T0 - 1 / t))


SPLIT = ((2, "NO2(g)"), (-1, "N2O4(g)"))
ch.conserved({"N2O4": 1}, {"NO2": 2})
assert f"{of('dfG', SPLIT):.2f} {of('dfH', SPLIT):.2f}" == "4.73 57.20" and f"{constant(SPLIT):.3f}" == "0.148"
K_SPLIT = 0.148                                        # the rounded number of the text


def alpha(k, p):
    """The part of N2O4 that is split at the total pressure p in bar."""
    return math.sqrt(k / (k + 4 * p))


# ------------------------------------------------------------------------------- the sealed tube of the opening
def brown(t, filled=None):
    """The partial pressure of NO2 (bar) and the part split at t, in a tube that has 1 bar at 25 °C and keeps its volume."""
    a = alpha(K_SPLIT, 1)
    p0 = (filled or 1 / (1 + a)) * t / T0              # what the gas would have as N2O4 only
    k = constant(SPLIT, t)
    p = (-k / 2 + math.sqrt(k * k / 4 + 4 * k * p0)) / 2
    assert abs(p * p / (p0 - p / 2) - k) < 1e-9
    return p, p / 2 / p0


TUBES = [(d, *brown(ZERO_C + d)) for d in (0, 25, 50)]
assert [f"{100 * a:.0f}" for _d, _p, a in TUBES] == ["7", "19", "39"]
_c = [p / (ZERO_C + d) for d, p, _a in TUBES]          # proportional to the concentration, which the eye sees
assert f"{_c[1] / _c[0]:.1f} {_c[2] / _c[0]:.1f}" == "2.6 5.3"


def shade(p, t=T0):
    """The colour of the brown gas, paler with less NO2: a sketch with the law of light in a coloured medium."""
    return tint(NO2, 0.97 * math.exp(-1.5 * p * T0 / t))


# ------------------------------------------------------------------- the ester of 1862 and 1863 (nernst1904, pages 448, 449, 569)
DAYS = ((0, 0.0), (10, 0.087), (19, 0.121), (41, 0.200), (64, 0.250), (103, 0.345), (137, 0.421), (167, 0.474), (190, 0.496))
K_ESTER = 4.0
RATE = 0.00575                                         # 1/day, for one mole of acid and one of alcohol, from the calculated column
ch.conserved({"CH3COOH": 1, "C2H5OH": 1}, {"CH3COOC2H5": 1, "H2O": 1})


def ester(t, back=False):
    """Moles of ester after t days from 1 mol acid + 1 mol alcohol, or from 1 mol ester + 1 mol water: dx/dt = k((1-x)^2 - x^2/4)."""
    e = math.exp(RATE * t)
    return (1 + e) / (0.5 + 1.5 * e) if back else (e - 1) / (1.5 * e - 0.5)


assert [f"{ester(t):.3f}" for t in (10, 19, 41, 64, 103, 137, 167, 190)] == [
    "0.054", "0.098", "0.190", "0.267", "0.365", "0.428", "0.472", "0.499"]      # the printed column has 0.429 for 0.428
for back in (False, True):                             # the formula fulfils the rate law
    for t in (5, 100, 400):
        x, slope = ester(t, back), (ester(t + 1e-3, back) - ester(t - 1e-3, back)) / 2e-3
        assert abs(slope - RATE * ((1 - x) ** 2 - x * x / K_ESTER)) < 1e-8
    assert abs(ester(5000, back) - 2 / 3) < 1e-9
assert f"{1000 * RATE / 9:.2f} {1000 * RATE:.2f}" == "0.64 5.75"                  # mmol in a day: at the end, and at the start

# moles of alcohol for one mole of acid, moles of ester at the end (nernst1904, page 449)
MIXES = ((0.05, 0.05), (0.18, 0.171), (0.33, 0.293), (0.50, 0.414), (1.00, 0.667), (2.00, 0.858), (8.00, 0.966))


def quotient(m, x):
    """[ester][water] / ([acid][alcohol]) for one mole of acid and m of alcohol."""
    return x * x / ((1 - x) * (m - x)) if m > x else math.inf


assert [f"{quotient(*r):.1f}" for r in MIXES[1:]] == ["3.9", "3.3", "3.4", "4.0", "4.5", "3.9"]


def ester_end(m, k=K_ESTER):
    """The root of x^2 = k (1 - x)(m - x) between 0 and m."""
    b = k * (1 + m)
    return (b - math.sqrt(b * b - 4 * (k - 1) * k * m)) / (2 * (k - 1))


assert [f"{ester_end(m):.3f}" for m, _x in MIXES] == ["0.049", "0.171", "0.298", "0.423", "0.667", "0.845", "0.967"]
# The printed calculated column has 0.311 and 0.945 for the third and the last. They do not fulfil the equation with K = 4.

# ----------------------------------------------------------------- N2O4 at 49.7 °C: mmHg, part split (nernst1904, page 440)
NATANSON = tuple((p * ATM / 760, a) for p, a in ((26.80, 0.930), (93.75, 0.789), (182.69, 0.690), (261.37, 0.630), (497.75, 0.493)))


def pressures(p, a):
    """The partial pressures of N2O4 and of NO2 at the total pressure p."""
    return (1 - a) / (1 + a) * p, 2 * a / (1 + a) * p


NAT_ROWS = [(p, *pressures(p, a)) for p, a in NATANSON]
assert [f"{p:.4f} {u:.4f} {v:.4f}" for p, u, v in NAT_ROWS] == [
    "0.0357 0.0013 0.0344", "0.1250 0.0147 0.1102", "0.2436 0.0447 0.1989", "0.3485 0.0791 0.2694", "0.6636 0.2254 0.4383"]
assert [f"{v / u:.1f}" for _p, u, v in NAT_ROWS] == ["26.6", "7.5", "4.5", "3.4", "1.9"]
NAT_K = [v * v / u for _p, u, v in NAT_ROWS]
assert [f"{k:.2f}" for k in NAT_K] == ["0.91", "0.82", "0.89", "0.92", "0.85"] and f"{sum(NAT_K) / 5:.2f}" == "0.88"
assert f"{constant(SPLIT, ZERO_C + 49.7):.2f}" == "0.87"

# ---------------------------------------------------------------------------------------- a crowd with dice, Section 5.1
FORTH, BACK_DICE = 1 / 3, 1 / 6                        # heads turns on a 1 or 2, tails turns on a 1


def crowd(n, rounds, seed, start=0):
    """The number of tails after each round, for n coins that start as heads."""
    rnd = random.Random(seed)
    tails, out = start, [start]
    for _ in range(rounds):
        gone = sum(rnd.random() < FORTH for _ in range(n - tails))
        home = sum(rnd.random() < BACK_DICE for _ in range(tails))
        tails += gone - home
        out.append(tails)
    return out


# ------------------------------------------------------------------------------------------------------------ drawings
O = 0.78
_n = 0.40                                              # half the distance of the two nitrogen atoms in the flat drawing
SHAPES = {"N2O4": [("N", -_n, 0, ), ("N", _n, 0)] + [("O", sx * (_n + 0.40), sy * 0.62) for sx in (-1, 1) for sy in (-1, 1)]}


def tube(c, x, y, w, h, fill, tip=0.55):
    """A sealed glass tube with its lower end at (x, y): round below, drawn to a point above."""
    r = w / 2
    low = [(x + r * math.cos(a), y + r + r * math.sin(a)) for a in (math.pi + math.pi * i / 24 for i in range(25))]
    pts = low + [(x + r, y + h - tip - 0.35), (x + 0.10, y + h - 0.25), (x, y + h), (x - 0.10, y + h - 0.25), (x - r, y + h - tip - 0.35)]
    c.path(pts, closed=True, color="ink", width=1.0, fill=fill)
    c.segment((x - 0.62 * r, y + r), (x - 0.62 * r, y + h - tip - 0.7), color="white", width=1.3)


def bath(c, x0, y0, x1, y1, level, colour=WATER, k=0.85):
    """A glass bath in section, filled up to the height level."""
    c.path([(x0, level), (x0, y0), (x1, y0), (x1, level)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    c.path([(x0 - 0.12, y1), (x0, y1 - 0.12), (x0, y0), (x1, y0), (x1, y1 - 0.12), (x1 + 0.12, y1)], width=1.0)
    c.segment((x0, level), (x1, level), color=colour, width=0.7)
