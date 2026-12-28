"""Shared by the figures of T6, Chapter 8: a sum over the ages, rows of tanks, a tube with dispersion, pieces, order two, and the test of Sheffield.

Everything is computed here, and `same` compares each printed number. The pulse of ten rows and the record of test 3.1 come from Chapter 7.
"""

import cmath
import math

from _t6 import root, simpson
from _t6_07 import E_PULSE, FULL, MEAN, PRINTED, READINGS, SLOPE, TESTS, TIME, WIDTH, figure, fmt, read, same, tanks_e, tanks_f

BAG, SAND = "#0F6868", "#C9A25B"


# ------------------------------------------------------------------------------------------ first order: the sum, the row, the tube that smears
def row_x(chances, n):
    """Conversion of n equal tanks, first order."""
    return 1 - (1 + chances / n) ** -n


def spread_of(pe):
    """The spread, sigma squared by mean squared, of a closed tube with dispersion."""
    return 2 / pe - 2 / pe ** 2 * (1 - math.exp(-pe))


def pe_of(spread):
    return root(lambda p: spread_of(p) - spread, 1e-3, 1e4)


def left_disp(s, pe):
    """What is left of A behind a closed tube with dispersion, first order with s chances. s may be complex: then it is the transform of E."""
    a = cmath.sqrt(1 + 4 * s / pe)
    return 4 * a * cmath.exp(pe * (1 - a) / 2) / ((1 + a) ** 2 - (1 - a) ** 2 * cmath.exp(-a * pe))


def disp_x(chances, pe):
    return 1 - left_disp(chances, pe).real


def disp_e(x, pe, n=40):
    """E of the closed tube with dispersion at the time x (space time 1), from its transform by the way of Talbot."""
    if x <= 0:
        return 0.0
    r = 2 * n / (5 * x)
    total = 0.5 * math.exp(r * x) * left_disp(r, pe).real
    for k in range(1, n):
        a = k * math.pi / n
        s = r * a * (1 / math.tan(a) + 1j)
        sig = a + (a / math.tan(a) - 1) / math.tan(a)
        total += (cmath.exp(x * s) * left_disp(s, pe) * (1 + 1j * sig)).real
    return r / n * total


for _s, _p, _a, _b in ((0.50, 2.56, 0.750, 0.763), (0.25, 6.83, 0.802, 0.809), (0.10, 18.94, 0.838, 0.840), (0.05, 38.97, 0.851, 0.852), (0.02, 98.99, 0.859, 0.859)):
    same(pe_of(_s), _p, 2)
    assert abs(row_x(2, 1 / _s) - _a) < 0.00051 and abs(disp_x(2, pe_of(_s)) - _b) < 0.00051, _s
for _p in (1, 5, 20, 60):                                                     # the curve gives back its area, its mean, its spread and its conversion
    _f = [simpson(lambda x, k=k, p=_p: x ** k * disp_e(x, p), 1e-4, 9, 600) for k in (0, 1, 2)]
    same(_f[0], 1, 2)
    same(_f[1], 1, 2)
    assert abs(_f[2] - 1 - spread_of(_p)) < 0.01, _p
    assert abs(1 - simpson(lambda x, p=_p: math.exp(-2 * x) * disp_e(x, p), 1e-4, 9, 600) - disp_x(2, _p)) < 0.002
for _n, _v in ((1, 0.667), (1.6, 0.727), (2, 0.750), (3, 0.784), (4, 0.802), (10, 0.838), (20, 0.851)):
    assert abs(row_x(2, _n) - _v) < 0.00051, _n
same(1 - math.exp(-2), 0.865, 3)


# ------------------------------------------------------------------------------------------ ten bags: the pulse of Chapter 7 with k = 0.6 per minute
K = 0.6
LEFT = [math.exp(-K * t) for t in TIME]
PART = [e * a for e, a in zip(E_PULSE, LEFT, strict=True)]
same(sum(PART), 0.2123, 4)
same(1 - math.exp(-K * MEAN), 0.866, 3)
same(K * MEAN / (1 + K * MEAN), 0.668, 3)
same(row_x(K * MEAN, (MEAN / WIDTH) ** 2), 0.792, 3)


def batch(c, d, n):
    """What a batch leaves of c after a slice of time with d chances: order n = 1, 2 or one half."""
    return c * math.exp(-d) if n == 1 else c / (1 + d * c) if n == 2 else max(0.0, math.sqrt(c) - d / 2) ** 2


def bags(d, n):
    """The pulse of ten rows, each bag closed: what is left."""
    return sum(e * batch(1, d * t, n) for t, e in zip(TIME, E_PULSE, strict=True))


def early(d, n):
    """The same pulse, but everybody who will leave together is mixed as early as the curve allows. Gives the rows (minutes to go, flow, before, after)."""
    flow = c = 0.0
    out = []
    for i in range(9, 0, -1):
        if E_PULSE[i]:
            c = (flow * c + E_PULSE[i]) / (flow + E_PULSE[i])
            flow += E_PULSE[i]
        if flow:
            out.append((i, flow, c, batch(c, d, n)))
            c = out[-1][3]
    return out


same(early(K, 1)[-1][3], 0.2123, 4)
same(bags(K, 2), 0.378, 3)
same(early(K, 2)[-1][3], 0.406, 3)
same(bags(K, 0.5), 0.12, 2)
same(early(K, 0.5)[-1][3], 0.036, 3)


# ------------------------------------------------------------------------------------------ a tank with bags that stay closed, or with all of it mixed
def tank_mixed(d, n):
    if n == 1:
        return d / (1 + d)
    if n == 2:
        return 1 - (math.sqrt(1 + 4 * d) - 1) / (2 * d)
    return 1 - ((math.sqrt(d * d + 4) - d) / 2) ** 2


def tank_bags(d, n):
    if n == 1:
        return d / (1 + d)
    end = 60 if n == 2 else 2 / d
    return 1 - simpson(lambda x: math.exp(-x) * batch(1, d * x, n), 0, end, 6000)


for _d, _m, _b, _t in ((2, 0.500, 0.539, 0.667), (10, 0.730, 0.799, 0.909)):
    assert abs(tank_mixed(_d, 2) - _m) < 0.0006 and abs(tank_bags(_d, 2) - _b) < 0.0006 and abs(_d / (1 + _d) - _t) < 0.0006
same(tank_mixed(1, 0.5), 0.618, 3)
same(tank_bags(1, 0.5), 0.568, 3)
_mid = (math.sqrt(5) - 1) / 2
same(1 - _mid / (1 + _mid), 0.618, 3)                                         # second order, tank first, then the tube
same(1 - (math.sqrt(3) - 1) / 2, 0.634, 3)                                    # tube first
same(1 - math.exp(-1) / 2, 0.816, 3)


# ------------------------------------------------------------------------------------------ pieces: past, dead, and a tube in front
def pieces_x(past, dead, chances=2.0):
    """First order: a share `past` of the stream goes round the vessel, a share `dead` of the volume does nothing."""
    return (1 - past) * (1 - 1 / (1 + chances * (1 - dead) / (1 - past)))


same(pieces_x(0, 0.2), 0.615, 3)
same(pieces_x(1 / 9, 0), 0.615, 3)
assert abs(pieces_x(0, 0.2) - pieces_x(1 / 9, 0)) < 1e-12


# ------------------------------------------------------------------------------------------ the salt tests
VESSELS = {"row-1": 1, "row-2": 2, "row-3": 3}
CAL = [(20 * float(r["salt_g_in_50_mL"]), float(r["mS_per_cm"])) for r in read("calibration")]


def bent(x):
    """Salt in g/L from the seventeen points of the authors, with a straight piece between two of them."""
    for (c0, m0), (c1, m1) in zip(CAL, CAL[1:]):
        if m0 < x <= m1:
            return c0 + (c1 - c0) * (x - m0) / (m1 - m0)
    return 0.0


def salt(test, zero=PRINTED):
    """The record in s and g/L."""
    return [(t, max(0.0, 1000 * SLOPE * (x - zero))) for t, x in READINGS[test]]


def reckon(rows, volume, flow, k=None, stretch=1.0):
    """Found, space time, mean, spread, N, and the conversion of first order with k (k tau = 2 when no k is given). stretch makes each time longer."""
    area = sum((u[1] + v[1]) / 2 * (v[0] - u[0]) for u, v in zip(rows, rows[1:]))
    many = lambda f: sum((u[1] * f(u[0]) + v[1] * f(v[0])) / 2 * (v[0] - u[0]) for u, v in zip(rows, rows[1:])) / area  # noqa: E731
    q = flow * 1000 / 60
    mean, tau = many(lambda t: t), volume / q
    s2 = many(lambda t: t * t) - mean ** 2
    k = k or 2 / tau
    return {"area": area, "found": area * q / 6500, "tau": tau, "mean": mean, "spread": s2 / mean ** 2, "n": mean ** 2 / s2, "x": 1 - many(lambda t: math.exp(-k * t * stretch))}


def test(name, zero=PRINTED, **kw):
    v, q = TESTS[name]
    return reckon(salt(name, zero), v * VESSELS.get(name, 1), q, **kw)


R31, OWN31 = test("3.1"), test("3.1", READINGS["3.1"][0][1])
for _k, _v, _d in (("found", 0.678, 3), ("tau", 291.9, 1), ("mean", 184.3, 1), ("spread", 0.624, 3), ("n", 1.60, 2), ("x", 0.60, 2)):
    same(R31[_k], _v, _d)
for _k, _v, _d in (("found", 0.728, 3), ("mean", 204.0, 1), ("n", 1.37, 2), ("x", 0.616, 3)):
    same(OWN31[_k], _v, _d)
SLOW = 1 / R31["found"]                                                       # by this factor the meter showed too little, if it was the meter
same(0.2 * SLOW, 0.295, 3)
same(291.9 / SLOW, 197.8, 1)
FLOW31 = test("3.1", stretch=SLOW)["x"]
same(FLOW31, 0.699, 3)
MEAN31 = test("3.1", stretch=R31["tau"] / R31["mean"])["x"]
same(MEAN31, 0.716, 3)
same(row_x(2, R31["n"]), 0.727, 3)
same(disp_x(2, pe_of(R31["spread"])), 0.741, 3)
LATE = (R31["tau"] - R31["found"] * R31["mean"]) / (1 - R31["found"])
same(LATE, 518, 0)
ROW = {n: (test(n), test(n, READINGS[n][0][1])) for n in VESSELS}
for _n, _a, _b in (("row-1", 3.7, 1.8), ("row-2", 4.7, 3.5), ("row-3", 8.2, 6.4)):
    same(ROW[_n][0]["n"], _a, 1)
    same(ROW[_n][1]["n"], _b, 1)


# ------------------------------------------------------------------------------------------ the lab with sand: a gulp of colour, seven cups
def cups(n, held, many=7):
    """The share of the colour in each cup. The bed is n equal tanks that hold `held` gulps, and the colour comes in during the first gulp."""
    at = [simpson(lambda u, i=i: tanks_f(n, (i - u) / held) if i > u else 0.0, 0, 1, 200) for i in range(many + 1)]
    return [b - a for a, b in zip(at, at[1:])]


BED = cups(8, 2.4)
same(sum(BED), 1.000, 3)

__all__ = ["BAG", "BED", "CAL", "E_PULSE", "FLOW31", "FULL", "K", "LATE", "LEFT", "MEAN", "MEAN31", "OWN31", "PART", "PRINTED", "R31", "READINGS", "ROW", "SAND", "SLOPE", "SLOW", "TESTS", "TIME", "WIDTH", "bags", "batch", "bent", "cups", "disp_e", "disp_x", "early", "figure", "fmt", "pe_of", "pieces_x", "reckon", "root", "row_x", "salt", "same", "simpson", "spread_of", "tank_bags", "tank_mixed", "tanks_e", "tanks_f", "test"]
