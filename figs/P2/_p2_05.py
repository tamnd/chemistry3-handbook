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

# ----------------------------------------------------------------- hydrogen iodide at 700 K, K = 55 of Chapter 7 (hinshelwood1929)
K_HI = 55
ch.conserved({"H2": 1, "I2": 1}, {"HI": 2})


def q_hi(x, h=1.0, i=1.0, hi=0.0):
    """The quotient of H2 + I2 <=> 2 HI at the extent x, from h, i and hi moles."""
    return (hi + 2 * x) ** 2 / ((h - x) * (i - x))


def halve(q, k, low, high, steps):
    """The middles and the quotients of the halving method, for a quotient that grows from low to high."""
    out = []
    for _ in range(steps):
        x = (low + high) / 2
        out.append((x, q(x)))
        low, high = (x, high) if q(x) < k else (low, x)
    return out


X_EVEN = math.sqrt(K_HI) / (2 + math.sqrt(K_HI))       # 1 mol H2 and 1 mol I2
assert abs(q_hi(X_EVEN) - K_HI) < 1e-9 and f"{X_EVEN:.3f} {2 * X_EVEN:.2f}" == "0.788 1.58"
X_BACK = halve(lambda x: q_hi(x, 0, 0, 2), K_HI, -1, 0, 60)[-1][0]               # 2 mol HI and nothing else
assert abs(2 + 2 * X_BACK - 2 * X_EVEN) < 1e-9 and f"{X_BACK:.3f}" == "-0.212"
_d = math.sqrt(165 ** 2 - 4 * 51 * 110)                # 4 x^2 = 55 (1 - x)(2 - x), that is 51 x^2 - 165 x + 110 = 0
X_ODD = (165 - _d) / 102                               # 1 mol H2 and 2 mol I2
assert f"{_d:.2f} {X_ODD:.3f} {(165 + _d) / 102:.2f}" == "69.17 0.939 2.30" and abs(q_hi(X_ODD, 1, 2) - K_HI) < 1e-9
STEPS = halve(lambda x: q_hi(x, 1, 2), K_HI, 0, 1, 12)
assert [f"{x:.4f} {q:.1f}" for x, q in STEPS[:6]] == ["0.5000 1.3", "0.7500 7.2", "0.8750 21.8", "0.9375 52.9", "0.9688 116.5", "0.9531 74.0"]
assert abs(STEPS[-1][0] - X_ODD) < 2 ** -12

# --------------------------------------------------------------------------------------------- the part that is split
assert [f"{alpha(K_SPLIT, p):.3f}" for p in (0.1, 0.5, 1, 5, 10)] == ["0.520", "0.262", "0.189", "0.086", "0.061"]
assert all(abs(alpha(0.88, p) - a) < 0.012 for p, a in NATANSON)
ACID = ((1, "CH3COO-(aq)"), (1, "H+(aq)"), (-1, "CH3COOH(aq)"))

# --------------------------------------------------------------------------------- the constant from the Gibbs energies
RT = R * T0 / 1000                                     # kJ/mol at 25 °C
assert f"{RT:.3f} {RT * math.log(10):.1f} {math.exp(1 / RT):.1f}" == "2.479 5.7 1.5"
IODIDE = ((2, "HI(g)"), (-1, "I2(g)"), (-1, "H2(g)"))
SHIFT = ((1, "CO2(g)"), (1, "H2(g)"), (-1, "CO(g)"), (-1, "H2O(g)"))
AMMONIA = ((2, "NH3(g)"), (-1, "N2(g)"), (-3, "H2(g)"))
MORE_O = ((2, "NO2(g)"), (-2, "NO(g)"), (-1, "O2(g)"))
VAPOUR = ((1, "H2O(g)"), (-1, "H2O(l)"))
OZONE = ((2, "O3(g)"), (-3, "O2(g)"))
IONS = ((1, "H+(aq)"), (1, "OH-(aq)"), (-1, "H2O(l)"))
LIME = ((1, "CaO(cr)"), (1, "CO2(g)"), (-1, "CaCO3(cr, \\text{calcite})"))
FLAME = ((2, "H2O(l)"), (-2, "H2(g)"), (-1, "O2(g)"))
ch.conserved({"H2": 1, "CO2": 1}, {"CO": 1, "H2O": 1})
ch.conserved({"NO": 2, "O2": 1}, {"NO2": 2})
ch.conserved({"N2": 1, "H2": 3}, {"NH3": 2})
ch.conserved({"O2": 3}, {"O3": 2})
assert [f"{of('dfG', x):.2f}" for x in (IODIDE, SHIFT, MORE_O, VAPOUR)] == ["-15.93", "-28.62", "-70.52", "8.56"]
assert [f"{constant(x):.1e}" for x in (IODIDE, SHIFT, MORE_O, OZONE, FLAME, ACID)] == [
    "6.2e+02", "1.0e+05", "2.3e+12", "6.6e-58", "1.2e+83", "1.8e-05"]
assert f"{constant(IODIDE):.0f} {constant(VAPOUR):.3f} {of('dfG', VAPOUR) + RT * math.log(0.016):.1f}" == "618 0.032 -1.7"
assert f"{1 / (1 + math.sqrt(constant(SHIFT))):.3f}" == "0.003" and f"{math.sqrt(618) / (2 + math.sqrt(618)):.4f}" == "0.9255"


def share(n):
    """The sum of n ln(n / all) for amounts of gases: what the mixing at 1 bar does to G/RT."""
    s = sum(n)
    return sum(v * math.log(v / s) for v in n if v > 0)


def valley(dg, start, change, x, p=1.0):
    """G in kJ of the mixture at the extent x and the pressure p, compared with the unmixed start with each gas at 1 bar."""
    n = [a + b * x for a, b in zip(start, change, strict=True)]
    return dg * x + RT * (share(n) + sum(n) * math.log(p))


BOTTOM = alpha(K_SPLIT, 1)
assert f"{valley(4.73, (1, 0), (-1, 2), BOTTOM):.2f} {BOTTOM:.2f}" == "-0.95 0.19"
assert min(range(1, 1000), key=lambda i: valley(4.73, (1, 0), (-1, 2), i / 1000)) == 189

# ------------------------------------------------------------------------------------------ half the room for the brown gas
def halved():
    """The pressures of NO2 and N2O4 (bar) at rest, just after the volume is halved, and at rest again; K and T stay."""
    a = alpha(K_SPLIT, 1)
    one, two = 2 * a / (1 + a), (1 - a) / (1 + a)
    all_pairs = 2 * (two + one / 2)
    end = (-K_SPLIT / 2 + math.sqrt(K_SPLIT ** 2 / 4 + 4 * K_SPLIT * all_pairs)) / 2
    return (one, two), (2 * one, 2 * two), (end, all_pairs - end / 2)


REST, JUMP, AGAIN = halved()
assert [f"{a:.3f} {b:.3f}" for a, b in (REST, JUMP, AGAIN)] == ["0.318 0.682", "0.636 1.364", "0.463 1.451"]
assert f"{sum(AGAIN):.2f} {JUMP[0] ** 2 / JUMP[1]:.2f}" == "1.91 0.30" and abs(AGAIN[0] ** 2 / AGAIN[1] - K_SPLIT) < 1e-9
# of 16 units N2O4: 3 split at rest (13 pairs, 6 single), 2 split again (14 pairs, 4 single)
assert [round(16 * p / 2 / (p / 2 + q)) for p, q in (REST, AGAIN)] == [3, 2]

# --------------------------------------------------------------------------------------------- the constant and the heat
assert f"{constant(SPLIT, 323.15):.2f} {constant(SPLIT, 273.15):.3f} {constant(SPLIT, 373.15):.1f}" == "0.88 0.018 15.3"
DEVILLE = ((26.7, 0.1996), (111.3, 0.9267))            # Deville and Troost, in vanthoff1896, pages 153 and 154: °C, part split at 1 atm
POINTS = [(ZERO_C + t, 4 * a * a / (1 - a * a) * ATM) for t, a in DEVILLE] + [(ZERO_C + 49.7, 0.88)]
assert [f"{k:.3g}" for _t, k in POINTS] == ["0.168", "24.6", "0.88"]
_a, _b = POINTS[:2]
assert f"{R * math.log(_b[1] / _a[1]) / (1 / _a[0] - 1 / _b[0]) / 1000:.1f}" == "56.5"
assert f"{of('dfH', AMMONIA):.1f} {of('dfH', SHIFT):.1f}" == "-92.2 -41.2"

# -------------------------------------------------------------------------------------------- ammonia (larson1923, 10 atm)
LARSON = ((325, 0.0401), (350, 0.0266), (375, 0.0181), (400, 0.0129), (425, 0.00919), (450, 0.00659), (475, 0.00516), (500, 0.00381))
_x = [1000 / (ZERO_C + t) for t, _k in LARSON]         # Table II: the root of K, for 1/2 N2 + 3/2 H2 <=> NH3, in 1/atm
_y = [math.log(k) for _t, k in LARSON]
_mx, _my = sum(_x) / 8, sum(_y) / 8
SLOPE = sum((a - _mx) * (b - _my) for a, b in zip(_x, _y, strict=True)) / sum((a - _mx) ** 2 for a in _x)
CUT = _my - SLOPE * _mx


def root_k(t):
    """The root of K of N2 + 3 H2 <=> 2 NH3 at t °C, from the straight line through the eight measured points."""
    return math.exp(CUT + SLOPE * 1000 / (ZERO_C + t))


assert max(abs(root_k(t) / k - 1) for t, k in LARSON) < 0.03
assert f"{SLOPE:.3f} {CUT:.2f}" == "6.199 -13.57"
SHAPE = math.sqrt(27 / 256)
assert f"{SHAPE:.3f}" == "0.325"


def part_ammonia(root, p):
    """The part y of ammonia at rest, from one N2 to three H2 at the pressure p: y / (1 - y)^2 = 0.325 p root."""
    c = SHAPE * p * root
    return (2 * c + 1 - math.sqrt(4 * c + 1)) / (2 * c)


for _p, _r in ((1, 0.0066), (200, 0.0066), (1, 762.0)):
    _v = part_ammonia(_r, _p)
    assert abs((_v * _p) ** 2 / ((1 - _v) * _p / 4 * (3 * (1 - _v) * _p / 4) ** 3) - _r ** 2) < 1e-6 * _r ** 2
assert [f"{100 * part_ammonia(0.00659, p):.2g}" for p in (1, 100, 200)] == ["0.21", "15", "24"]
assert [f"{constant(AMMONIA, t):.2g}" for t in (298.15, 400, 500, 723.15)] == ["5.8e+05", "45", "0.17", "0.00019"]
assert f"{part_ammonia(math.sqrt(constant(AMMONIA)), 1):.2f}" == "0.94"
