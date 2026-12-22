"""Shared by the figures of F1, Chapter 11: the colours of the chapter, the shares of the isotopes, and the counts of the text.

The shares are those of the Live Chart of Nuclides (iaealivechart2026). Each number that the text gives is computed here again,
with an `assert`. A picture that uses chance has a fixed seed and the word "simulated".
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
LIGHT = "#4C7391"        # the light isotope, and the curve of an exact count; grey-blue
HEAVY = "#B3471B"        # the heavy isotope, and what somebody guessed wrongly; red-brown
MARK = "#0F6868"         # the row or the line that the text speaks of; green
THIRD = "#5B3E8C"        # a third thing; violet

NA = 6.02214076e23       # 1/mol, codata2022

# ----------------------------------------------------------------------------------- shares (iaealivechart2026)
BR81 = 0.4935            # the share of bromine-81; bromine-79 has 0.5065
C13 = 0.0106             # the share of carbon-13, with an uncertainty of 0.0006
H2 = 0.000145            # the share of hydrogen-2


def ways(n, k):
    """The number of ways to choose k of n places, counted as in the derivation and not with math.comb."""
    top = math.prod(range(n - k + 1, n + 1))
    assert top % math.factorial(k) == 0
    return top // math.factorial(k)


def binomial(n, p):
    """The chances of 0, 1, ... n heavy atoms on n places, when each place has one with the chance p."""
    out = [ways(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    assert abs(sum(out) - 1) < 1e-12
    return out


assert all(ways(n, k) == math.comb(n, k) for n in range(12) for k in range(n + 1))
assert ways(10, 4) == 210 == 5040 // 24 and ways(5, 2) == 10
assert [ways(4, k) for k in range(5)] == [1, 4, 6, 4, 1]

# carbon tetrabromide
CBR4 = binomial(4, BR81)
assert [f"{100 * x:.1f}" for x in CBR4] == ["6.6", "25.6", "37.5", "24.4", "5.9"]
assert [f"{100 * CBR4[k] / ways(4, k):.2f}" for k in range(5)] == ["6.58", "6.41", "6.25", "6.09", "5.93"]


def beside(n):
    """The lines M+1 and M+2 of a molecule with n carbon atoms, as shares of the line M; carbon alone."""
    p = binomial(n, C13)
    return p[1] / p[0], (p[2] / p[0] if n > 1 else 0.0)


STEP = C13 / (1 - C13)
assert f"{100 * STEP:.2f}" == "1.07" and all(math.isclose(beside(n)[0], n * STEP) for n in (1, 10, 20, 60, 100))
assert [f"{100 * beside(n)[0]:.1f}" for n in (1, 10, 60, 100)] == ["1.1", "10.7", "64.3", "107.1"]
assert [f"{100 * beside(n)[1]:.1f}" for n in (10, 60)] == ["0.5", "20.3"]
assert round(22 / 1.07, 1) == 20.6 and round(100 * 30 * H2, 1) == 0.4 and round((22 - 0.4) / 1.07, 1) == 20.2
assert round(1 / 0.9894 ** 1000, -3) == 42000 and round(100 * 0.9894 ** 100, 1) == 34.5

# the bacterium of the opening
IONS = 1.5e-15 * 10 ** -7.5 * NA
assert round(IONS, 1) == 28.6 and round(1.5e-15 * 1e-7 * NA) == 90 and f"{1e-3 * 1e-7 * NA:.1e}" == "6.0e+13"
