"""Shared by the figures of F1, Chapter 12: the colours of the chapter, the polonium, and the size of a gap.

The half-life of polonium-210 comes from the table of radionuclides (lnhb). Each number that the text gives is computed here or
in the figure, with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
EXACT = "#0F6868"        # the true curve; green
SHORT = "#B3471B"        # the short formula or the tangent; red-brown
MORE = "#5B3E8C"         # a better stand-in, or a bound; violet
THIRD = "#4C7391"        # a fourth thing; grey-blue

HALF = 138.3763          # d, polonium-210 (lnhb)
K = math.log(2) / HALF   # 1/d
assert (round(K, 7), round(1 / K, 1), round(100 * (1 - math.exp(-K)), 2)) == (0.0050091, 199.6, 0.5)


def curve(t):
    """The share of the polonium that is left after t days."""
    return math.exp(-K * t)


def line(t):
    """The same with the tangent at the start."""
    return 1 - K * t


def gap(t):
    """The curve less the line. math.expm1 keeps the digits when t is small."""
    return math.expm1(-K * t) + K * t


def bound(t):
    return (K * t) ** 2 / 2


def root(f, a, b):
    """The zero of f between a and b, by halving. f changes its sign there."""
    assert f(a) * f(b) < 0
    for _ in range(200):
        m = (a + b) / 2
        a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)
    return (a + b) / 2


# the numbers of the opening and of 12.1
assert [round(100 * f(30), 1) for f in (line, curve)] == [85.0, 86.0] or [round(line(30), 3), round(curve(30), 3)] == [0.850, 0.860]
assert round(100 * curve(200)) == 37 and abs(line(200)) < 0.002
assert [f"{t} {K * t:.3f} {line(t):.4f} {curve(t):.4f} {gap(t):.4f}" for t in (10, 20, 40, 80, 160)] == [
    "10 0.050 0.9499 0.9511 0.0012", "20 0.100 0.8998 0.9047 0.0049", "40 0.200 0.7996 0.8184 0.0188", "80 0.401 0.5993 0.6698 0.0706",
    "160 0.801 0.1985 0.4487 0.2501"]
assert all(0 < gap(t) < bound(t) and math.isclose(gap(t), curve(t) - line(t), abs_tol=1e-12) for t in range(1, 400))
assert [round(100 * gap(t) / curve(t), 1) for t in (30, 60)] == [1.2, 5.5] and round(100 * gap(100) / curve(100)) == 18
LIMIT = root(lambda u: (math.exp(-u) - 1 + u) / math.exp(-u) - 0.01, 0.01, 1)
assert round(LIMIT, 3) == 0.135 and round(LIMIT / K) == 27
ATOMS = 1e-3 / 209.98 * 6.02214076e23
assert f"{ATOMS:.2e}" == "2.87e+18" and round(math.log2(ATOMS), 1) == 61.3 and round(math.log2(ATOMS) * HALF / 365.25) == 23
