"""Shared by the figures of the problems of F1, Chapter 9. Each number of the problems and of their solutions is checked here."""

import math

import numpy as np

from _f1_09 import ANTI, SYM
from _f1_09c import chain, solve


def keeps(m, *pairs):
    """Is each arrow kept by the matrix, with its factor?"""
    return all(np.allclose(np.array(m, float) @ v, k * np.array(v, float)) for k, v in pairs)


# ------------------------------------------------------------------- first steps
SQUARES = ([[2, 0], [1, 1]], [[1, 1], [0, 1]], [[0, 1], [1, 0]])
assert [round(float(np.linalg.det(m))) for m in SQUARES] == [2, 1, -1]
assert keeps(SQUARES[0], (2, (1, 1)), (1, (0, 1))) and keeps(SQUARES[1], (1, (1, 0))) and keeps(SQUARES[2], (1, (1, 1)), (-1, (1, -1)))
assert keeps([[3, 1], [1, 3]], (4, (1, 1)), (2, (1, -1))) and keeps([[5, 2], [2, 2]], (6, (2, 1)), (1, (1, -2)))
assert keeps([[1, 2], [0, 3]], (1, (1, 0)), (3, (1, 1)))
HIDDEN = np.array([[1.2, 0.8], [0.4, 1.6]])
assert keeps(HIDDEN, (2, (1, 1)), (0.8, (2, -1)))
REACT, SHAKE = np.array([[0.5, 0], [0.5, 1]]), np.array([[0.1, 0], [0, 1]])
assert np.allclose(SHAKE @ REACT @ (100, 0), (5, 50)) and np.allclose(REACT @ SHAKE @ (100, 0), (5, 5))
assert np.allclose(SHAKE @ REACT, [[0.05, 0], [0.5, 1]]) and np.allclose(REACT @ SHAKE, [[0.05, 0], [0.05, 1]])


def row(ks):
    """The table of a chain of reactions with the constants ks; the last substance is the end."""
    n = len(ks) + 1
    return np.array([[-ks[j] if i == j else ks[j] if i == j + 1 else 0 for j in range(n - 1)] + [0] for i in range(n)], float)


def later(m, start, t):
    """The amounts at the time t."""
    w, v = np.linalg.eig(m)
    return np.real((v * np.exp(w * t)) @ np.linalg.solve(v, np.array(start, float)))


assert round(math.log(100) / 0.030) == 154 and abs(later(row((2.0, 0.030, 0.50)), (1, 0, 0, 0), 156)[3] - 0.99) < 1e-4
assert round(1.0 * 0.5 * 2 / ((2 - 0.03) * (0.5 - 0.03)), 2) == 1.08

# ------------------------------------------------------------------- two ideas
assert keeps([[-0.02, 0.03], [0.02, -0.03]], (0, (3, 2)), (-0.05, (1, -1))) and round(math.log(2) / 0.05, 1) == 13.9
PLACES = np.array([[1 / 16, -1 / 16, 0], [-1 / 12, 2 / 12, -1 / 12], [0, -1 / 16, 1 / 16]])
assert keeps(PLACES, (0, (1, 1, 1)), (1 / 16, (1, 0, -1)), (1 / 16 + 2 / 12, (1, -8 / 3, 1)))
assert np.allclose(np.array((1, 1, 1)) * 4 / 11 + np.array((1, 0, -1)) / 2 + np.array((1, -8 / 3, 1)) * 3 / 22, (1, 0, 0))
U, C = 1.66053906892e-27, 299792458
assert round(31.97 * U * (2 * math.pi * C * 65800) ** 2, -1) == 820 and round(15.995 * U * (2 * math.pi * C * 133300) ** 2) == 1675
RATIO = math.sqrt(1 + 2 * 31.97 / 12)
assert (round(RATIO, 3), round(1535 / 658, 3), round(658 * RATIO), round(100 * (658 * RATIO / 1535 - 1), 1)) == (2.516, 2.333, 1655, 7.8)


def down(gap):
    """How far the lower level goes down, in units of the coupling."""
    return math.sqrt((gap / 2) ** 2 + 1) - gap / 2


assert [round(down(g), 4) for g in (5, 10, 20)] == [0.1926, 0.0990, 0.0499]
assert round(100 * down(10) ** 2 / (1 + down(10) ** 2), 2) == 0.97
assert keeps([[1, 4], [2, 3]], (5, (1, 1)), (-1, (2, -1))) and np.allclose(np.array([[1, 4], [2, 3]]) @ (1, -2), (-7, -4))
assert keeps([[-12, -3], [-3, -4]], (-13, (3, 1)), (-3, (1, -3))) and 2 * -13 - (-12 - 4) == -10
F, DF = 0.80, 1 / 80                                   # swings per second: the mean, and half of the distance of the two modes
assert (round(1 / (F - DF), 3), round(1 / (F + DF), 3)) == (1.270, 1.231)
W2 = (2 * math.pi * (F - DF)) ** 2, (2 * math.pi * (F + DF)) ** 2
assert round(W2[0], 1) == 24.5 and round(W2[1], 1) == 26.1 and round((W2[1] - W2[0]) / 2, 2) == 0.79


def heavy(o, k):
    """The antisymmetric stretch from the 2,349 of the light molecule, with the masses o and k."""
    return ANTI * math.sqrt((1 / o + 2 / k) / (1 / 15.995 + 2 / 12))


assert (round(heavy(15.995, 13.003)), round(heavy(17.999, 12))) == (2282, 2313) and round(heavy(15.995, 13.003) / ANTI, 4) == 0.9715
assert round(SYM * math.sqrt(15.995 / 17.999)) == 1257

# ------------------------------------------------------------------- an evening each
RING = chain(3, ring=True)
assert keeps(RING, (2, (1, 1, 1)), (-1, (1, 0, -1)), (-1, (1, -2, 1))) and round(2 * solve(chain(3))[0][0], 2) == 2.83
HALF = (3.097, 27.06, 19.71)                           # min: Po-218, Pb-214, Bi-214 (iaearadonchain2026)
KS = [math.log(2) / h for h in HALF]
RADON = row(KS)
assert [round(k, 4) for k in KS] == [0.2238, 0.0256, 0.0352] and round(KS[1] / (KS[2] - KS[1]), 2) == 2.68
assert round(27.06 / 19.71, 2) == 1.37 and round(27.06 / (27.06 - 19.71), 1) == 3.7
LATE = KS[1] / (KS[2] - KS[1])
assert keeps(RADON, (-KS[1], (0, 1, LATE, -1 - LATE)), (-KS[2], (0, 0, 1, -1)), (0, (0, 0, 0, 1)))
assert [round(v) for v in later(RADON, (1000, 0, 0, 0), 180)] == [0, 11, 24, 964]
KAPPA = 0.43


def rest(cm):
    """The part of its first size that the swing of the first pendulum has at the best moment, for a partner of `cm`."""
    d = abs(9.81 / 0.50 - 981 / cm) / 2
    return d / math.hypot(d, KAPPA)


assert [round(rest(v), 2) for v in (50, 49.8, 49, 48)] == [0, 0.09, 0.42, 0.69]

# ------------------------------------------------------------------- more numbers of the solutions
S_SUM, S_DIFF = 31.97 * U * (2 * math.pi * C * 65800) ** 2, (2 * math.pi * C * 153500) ** 2 * U / (1 / 31.97 + 2 / 12)
assert (round(S_SUM), round((S_SUM + S_DIFF) / 2), round((S_SUM - S_DIFF) / 2)) == (816, 758, 57)
assert round(100 * (S_SUM - S_DIFF) / (S_SUM + S_DIFF), 1) == 7.5 and round(100 * 128 / 1547, 1) == 8.3
assert round(RATIO, 4) == 2.5156 and round(31.97 * U * 1e26, 3) == 5.309 and round(2 * math.pi * C * 65800 / 1e14, 3) == 1.239
assert [round(abs(19.62 - 981 / cm) / 2, 3) for cm in (49.8, 49, 48)] == [0.039, 0.2, 0.409] and round(rest(49.9), 2) == 0.05
assert round(KS[1] / KS[2], 2) == 0.73 and round(math.log(2) / 0.020) == 35 and np.allclose(REACT @ (100, 0), (50, 50))
