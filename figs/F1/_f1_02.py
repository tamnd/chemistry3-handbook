"""Shared by the figures of F1, Chapter 2: the colours of the chapter, the ruler of powers of ten, and the numbers of the text.

Each number that the text gives is computed here again and checked with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
BLUE = "#4C7391"         # a ruler that counts amounts, and the first of two things
GREEN = "#0F6868"        # a ruler that counts factors, and a logarithm
RED = "#B3471B"          # the thing to look at, or a step
VIOLET = "#5B3E8C"       # the third thing
BROWN = "#8A5A12"        # sugar

N_A = 6.02214076e23      # 1/mol
lg = math.log10


def power(k):
    """The label of a power of ten."""
    return f"10^{{{k}}}"


def comma(n):
    """A whole number for a label in math, with commas from 10,000 on."""
    return f"{n:,}".replace(",", "{,}") if n >= 10_000 else str(n)


def ruler(c, x0, y, unit, lo, hi, color="ink", minor=True, every=1, names=None, side="below", length=5.0):
    """A ruler of powers of ten from 10^lo to 10^hi at the height y. Returns the function from a number to its place."""
    c.segment((x0, y), (x0 + unit * (hi - lo), y), color=color, width=1.0)
    for k in range(lo, hi + 1):
        c.tick((x0 + unit * (k - lo), y), (0, 1), length=length, color=color, width=0.9)
        if (k - lo) % every == 0:
            c.label((x0 + unit * (k - lo), y), names[k - lo] if names else power(k), pos=side, size="footnotesize", gap=5,
                    tick=True)
        if minor and k < hi:
            for m in range(2, 10):
                c.tick((x0 + unit * (k - lo + lg(m)), y), (0, 1), length=length * 0.55, color=color, width=0.5)
    return lambda x: x0 + unit * (lg(x) - lo)


def arc(c, a, b, y, height, color=RED, width=1.0, arrow="->"):
    """A jump from a to b above the line y."""
    pts = [((a + b) / 2 - (b - a) / 2 * math.cos(math.pi * i / 24), y + height * math.sin(math.pi * i / 24)) for i in range(25)]
    c.path(pts, color=color, width=width, arrow=arrow)


# ------------------------------------------------------------------------------- the ruler to the Moon (nasamoon2026)
MOON = 385000                                          # km
PLACE = {ph: 10.0 ** (14 - ph) for ph in range(1, 15)}  # mm from the zero, 1 mm for 1e-14 mol/L
assert PLACE[14] == 1 and PLACE[13] == 10 and PLACE[11] == 1000 and PLACE[8] == 1e6 and PLACE[5] == 1e9
assert PLACE[4] / 1e6 == 1e4 and round(40000 / 1e4) == 4                         # km, a quarter of the way round
assert PLACE[3] / 1e6 < MOON < PLACE[2] / 1e6 and round(PLACE[1] / 1e6 / MOON) == 26


# ------------------------------------------------------------------------------- the row of glasses
DROP = 5.0e-5                                          # L
IN_DROP = 1.0 * DROP * N_A                             # sugar molecules in a drop of the first glass, 1 mol/L
SUGAR = 12 * 12.011 + 22 * 1.008 + 11 * 15.999         # g/mol, sucrose
assert round(SUGAR) == 342 and f"{IN_DROP:.1e}" == "3.0e+19"
assert round(IN_DROP / 1e19) == 3 and round(IN_DROP / 1e20, 1) == 0.3


# ------------------------------------------------------------------------------- the two ends of the scale of concentrations
WATER = 997.05 / 18.015                                # mol/L, water at 25 °C
ONE_LITRE, ONE_DROP = 1 / N_A, 1 / N_A / DROP          # mol/L, one molecule in a litre and in a drop
CUBE = 3.0 / SUGAR / 2.5e6                             # mol/L, a sugar cube of 3 g in a pool of 2,500,000 L
SALT = 9.0 / 58.44                                     # mol/L, 9 g of table salt in a litre
assert round(WATER) == 55 and f"{ONE_LITRE:.1e}" == "1.7e-24" and f"{ONE_DROP:.1e}" == "3.3e-20"
assert round(lg(WATER / ONE_DROP)) == 21 and f"{CUBE:.1e}" == "3.5e-09" and round(SALT, 2) == 0.15


# ------------------------------------------------------------------------------- the places inside one step
PLACES = [lg(k) for k in range(1, 11)]
assert [round(p, 2) for p in PLACES] == [0, 0.30, 0.48, 0.60, 0.70, 0.78, 0.85, 0.90, 0.95, 1]
assert round(math.sqrt(10), 2) == 3.16 and round(3.16 ** 2, 2) == 9.99 and 2 ** 10 == 1024
assert round(lg(0.0038), 2) == -2.42


# ------------------------------------------------------------------------------- doublings
ROUNDS = 9 / lg(2)
assert round(ROUNDS, 1) == 29.9 and round(9 / 0.301, 1) == 29.9 and 2 ** 29 < 1e9 < 2 ** 30
assert round(lg(6.02214076e23), 2) == 23.78 and f"{10 ** -3.30:.1e}" == "5.0e-04" and round(lg(200), 2) == 2.30


# ------------------------------------------------------------------------------- the logarithm of a quantity
EDGE = 55e-9                                           # m, a cube with one hydrogen ion at pH 5
assert round(1e-5 * N_A * 1e3 * EDGE ** 3) == 1 and round(1e-3 * N_A * 1e3 * EDGE ** 3) == 100
assert WATER * N_A * 1e3 * EDGE ** 3 > 5e6
MIX = (1e-3 + 1e-5) / 2                                # mol/L, equal volumes of pH 3 and pH 5
assert round(-lg(MIX), 2) == 3.30 and round((1e-3 + 10 * 1e-5) / 11, 12) == 1e-4
for step, percent in ((0.01, 2.33), (0.02, 4.71), (0.04, 9.65), (0.10, 25.89), (0.30, 99.53)):
    assert round(100 * (10 ** step - 1), 2) == percent
assert [f"{10 ** -p:.1e}" for p in (4.26, 4.28, 4.24)] == ["5.5e-05", "5.2e-05", "5.8e-05"]
TEN_STEP = 8.314462618 * 298.15 * math.log(10) / 1000  # kJ/mol, one factor of ten in K at 25 °C
assert round(TEN_STEP, 3) == 5.708 and round(20 / TEN_STEP, 3) == 3.504 and round(40 / TEN_STEP, 3) == 7.008
assert f"{10 ** 3.504:.1e}" == "3.2e+03" and f"{10 ** 7.008:.1e}" == "1.0e+07" and f"{10 ** (1 / TEN_STEP):.2f}" == "1.50"


# ------------------------------------------------------------------------------- the number e
RADON = 3.8232                                         # d, the half-life of radon-222 (lnhb)
K_RADON = math.log(2) / RADON
assert round(K_RADON, 4) == 0.1813 and round(K_RADON / math.log(10), 4) == 0.0787
assert [round(1000 * (1 - K_RADON / n) ** n, 1) for n in (1, 2, 4, 24, 1000)] == [818.7, 826.9, 830.7, 833.6, 834.2]
assert round(math.exp(-K_RADON), 4) == 0.8342 and round(math.exp(-10 * K_RADON), 3) == 0.163
assert round(3 / lg(2), 2) == 9.97 and round(3 / lg(2) * RADON, 1) == 38.1
assert [round((1 + 1 / n) ** n, 4) for n in (1, 2, 12, 365)] == [2, 2.25, 2.6130, 2.7146]
assert round((1 + 1e-6) ** 1e6, 5) == 2.71828 and round(math.log(10), 6) == 2.302585


# ------------------------------------------------------------------------------- straight lines from curves
def log_lines(c, f, lo, hi, axis="y"):
    """The thin lines of logarithmic paper between the powers of ten from 10^lo to 10^hi, on a frame whose axis is a decimal logarithm."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    for k in range(lo, hi):
        for m in range(2, 10):
            s = k + lg(m)
            c.segment(*((f(x0, s), f(x1, s)) if axis == "y" else (f(s, y0), f(s, y1))), color="light", width=0.45, layer=0)


def line_of(xs, ys):
    """The slope and the height at 0 of the best line, the uncertainty of the slope, and what is left of each point."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    wide = sum((x - mx) ** 2 for x in xs)
    m = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / wide
    rest = [y - my - m * (x - mx) for x, y in zip(xs, ys, strict=True)]
    return m, my - m * mx, math.sqrt(sum(d * d for d in rest) / (n - 2) / wide), rest


assert [round(100 * 10 ** (-t / 10), 1) for t in (0, 2, 4, 6, 8, 10)] == [100, 63.1, 39.8, 25.1, 15.8, 10.0]
assert round(math.log(101 / 100), 2) == 0.01 and round(math.log(3 / 2), 2) == 0.41 and round(math.log(1000), 1) == 6.9

# The vapour pressure of water in Pa from the formula of iapws1992 (data/P2/iapws-ice-water).
T_C, P_C = 647.096, 22.064e6
WAGNER = ((-7.85951783, 1), (1.84408259, 1.5), (-11.7866497, 3), (22.6807411, 3.5), (-15.9618719, 4), (1.80122502, 7.5))


def vapour(t):
    return P_C * math.exp(T_C / t * sum(a * (1 - t / T_C) ** x for a, x in WAGNER))


WARM = (20, 25, 40, 60, 80, 100)                       # °C
INVERSE = [1000 / (t + 273.15) for t in WARM]          # 1000 K/T
LN_P = [math.log(round(vapour(t + 273.15))) for t in WARM]            # from the whole pascals of the table in the text
assert [round(vapour(t + 273.15)) for t in WARM] == [2339, 3170, 7385, 19947, 47416, 101418]
assert [round(x, 4) for x in INVERSE] == [3.4112, 3.3540, 3.1934, 3.0017, 2.8317, 2.6799]
assert [round(y, 4) for y in LN_P] == [7.7575, 8.0615, 8.9072, 9.9008, 10.7667, 11.5270]
V_SLOPE, V_HEIGHT, _, V_REST = line_of(INVERSE, LN_P)
R_GAS = 8.314462618e-3                                 # kJ/(mol K)
assert round(1000 * V_SLOPE, -1) == -5160 and round(-1000 * V_SLOPE * R_GAS, 1) == 42.9
assert round(1000 * (11.5270 - 7.7575) / (2.6799 - 3.4112)) == -5155            # with the digits that the table prints
assert [round(d, 3) for d in V_REST] == [-0.013, -0.004, 0.012, 0.017, 0.006, -0.017]
PAIRS = [1000 * R_GAS * (b - a) / (x - y) for a, b, x, y in zip(LN_P, LN_P[1:], INVERSE, INVERSE[1:], strict=False)]
assert round(PAIRS[0], 1) == 44.2 and round(PAIRS[-1], 1) == 41.7 and round(vapour(373.15) / vapour(293.15)) == 43


# ------------------------------------------------------------------------------- the emanation of 1900 (data/F1/rutherford-1900)
THORON = 55.8                                          # s, the half-life of radon-220 (lnhb)
LEAK = 0.006                                           # the rest current that the lab tries


def emanation():
    """The times in s and the currents of Table III."""
    from chb.figlib import physics as ph
    t = ph.read_table("data/F1/rutherford-1900/extract/run.csv")
    ts, cs = [float(x) for x in t["t_s"]], [float(x) for x in t["current"]]
    m, _, u, rest = line_of(ts, [math.log(x) for x in cs])
    half = math.log(2) / -m
    assert round(half, 1) == 60.6 and round(half * u / -m, 1) == 2.2 and round(-m, 5) == 0.01145 and round(u, 5) == 0.00042
    assert 0.2 < max(abs(d) for d in rest) < 0.25
    m6, _, u6, _ = line_of(ts[:6], [math.log(x) for x in cs[:6]])
    assert round(math.log(2) / -m6, 1) == 53.8 and round(math.log(2) / m6 ** 2 * u6, 1) == 1.3
    ml, _, _, _ = line_of(ts, [math.log(x - LEAK) for x in cs])
    assert round(math.log(2) / -ml, 1) == THORON
    assert round(-360 * math.log(2) / math.log(0.018), 1) == 62.1
    return ts, cs
