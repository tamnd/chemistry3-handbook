"""Shared by the figures of F1, Chapter 12, Section 12.3: a weak acid, its short formula, and the steps that repair it.

All concentrations are pure numbers of mol/L. The pKa values are those of P2, Chapter 8 (iupac2026).
"""

import math

ETHANOIC, FLUORIC, AMMONIUM = 4.76, 3.16, 9.25
KA = 10 ** -ETHANOIC
KW = 1e-14
FIVE = (1, 0.1, 0.01, 0.001, 0.0001)


def exact(ka, c):
    """h from the quadratic h^2 + ka h = ka c, in the form that keeps its digits (Section 12.4)."""
    return 2 * ka * c / (ka + math.sqrt(ka * ka + 4 * ka * c))


def short(ka, c):
    return math.sqrt(ka * c)


def full(ka, c):
    """h from the balance of the charges with the water, by halving on a logarithmic scale."""
    a, b = 1e-14, 100.0
    for _ in range(120):
        m = math.sqrt(a * b)
        a, b = (m, b) if m < ka * c / (m + ka) + KW / m else (a, m)
    return math.sqrt(a * b)


def split(ka, c):
    return exact(ka, c) / c


def steps(ka, c, n):
    """The short formula, and then n times the answer put back in."""
    out = [short(ka, c)]
    for _ in range(n):
        out.append(math.sqrt(ka * (c - out[-1])))
    return out


def miss(f):
    """How much too high the short formula is, in percent, when the share f has split."""
    return 100 * (1 / math.sqrt(1 - f) - 1)


assert f"{KA:.3g}" == "1.74e-05"
H = exact(KA, 0.1)
assert (round(H, 5), round(short(KA, 0.1), 5), round(0.1 / H)) == (0.00131, 0.00132, 76)
assert [f"{v * 1e6:.3f}" for v in (H * H, KA * H, KA * 0.1)] == ["1.715", "0.023", "1.738"]
SHARES = [split(KA, c) for c in FIVE]
assert [float(f"{100 * f:.2g}") for f in SHARES] == [0.42, 1.3, 4.1, 12, 34]
assert [float(f"{miss(f):.2g}") for f in SHARES] == [0.21, 0.66, 2.1, 6.8, 23]
assert [float(f"{50 * f:.2g}") for f in SHARES] == [0.21, 0.65, 2.0, 6.2, 17]
assert all(math.isclose(short(KA, c) / exact(KA, c), 1 + miss(f) / 100) for c, f in zip(FIVE, SHARES))
assert round(0.95 / 0.05 ** 2) == 380 and round(0.98 / 0.02 ** 2) == 2450 and round(miss(0.05), 1) == 2.6 and round(miss(0.02), 1) == 1.0
assert round(math.log10(1 + miss(0.05) / 100), 3) == 0.011
assert [f"{x * 1e4:.4f}" for x in steps(KA, 0.001, 3)] == ["1.3183", "1.2283", "1.2346", "1.2342"] and f"{exact(KA, 0.001) * 1e4:.4f}" == "1.2342"
FACTOR = [-f / (2 * (1 - f)) for f in (split(KA, 0.001), split(KA, 0.0001), split(10 ** -FLUORIC, 0.001))]
assert [float(f"{v:.2g}") for v in FACTOR] == [-0.07, -0.26, -0.62]
HF = exact(10 ** -FLUORIC, 0.001)
assert (f"{HF:.1e}", round(100 * HF / 0.001), round(-math.log10(HF), 2), round(-math.log10(short(10 ** -FLUORIC, 0.001)), 2)) == ("5.5e-04", 55, 3.26, 3.08)
HF_ERRORS = [100 * (x / HF - 1) for x in steps(10 ** -FLUORIC, 0.001, 9)]
assert [round(e) for e in HF_ERRORS[:5]] == [50, -39, 22, -15, 9] and 0.7 < abs(HF_ERRORS[9]) < 1
NH4 = 10 ** -AMMONIUM
assert round(100 * (short(NH4, 1e-4) / full(NH4, 1e-4) - 1)) == -8 and round(100 * split(NH4, 1e-4), 1) == 0.2
assert abs(50 * KW / (NH4 * 1e-4) - 9) < 0.2                 # half of the share of the water: the estimate, 8.9 percent
