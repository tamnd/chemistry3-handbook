"""Shared by the figures of F3, Chapter 13, the labs and the problems: a simulated ball of clay, the Sun with votes, chances and many balls.

Each number that the lab pages, the problems and the solutions give is checked here with an `assert`.
"""

import math
import random

from _f3_13 import AU, BALL, CONST, FIRST, NA, SEVEN, SUN, count, join

# The simulated lab. The ball is 30.4 mm wide on the average, its shape scatters by 0.4 mm and a reading by 0.3 mm. The books lean a little, so
# that each width comes out 0.3 mm too large. A volume from the water scatters by 0.5 mL.
TRUE_D, LEAN = 30.4, 0.3
TRUE_V = math.pi / 6 * TRUE_D ** 3 / 1000
_rng = random.Random(4)
WIDTHS = [round(2 * (TRUE_D + LEAN + _rng.gauss(0, 0.4) + _rng.gauss(0, 0.3))) / 2 for _ in range(10)]
WATER = [round(5 * (TRUE_V + _rng.gauss(0, 0.5))) / 5 for _ in range(3)]


def mean_u(xs):
    m = sum(xs) / len(xs)
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return m, s, s / math.sqrt(len(xs))


D_MEAN, D_S, D_U = mean_u(WIDTHS)
V_BALL = math.pi / 6 * D_MEAN ** 3 / 1000
V_BALL_U = V_BALL * 3 * D_U / D_MEAN
W_MEAN, W_S, W_U = mean_u(WATER)

# The fifteen distances to the Sun with votes, as if each limit were one standard uncertainty: (year, name, mean, widened uncertainty, Birge ratio)
RUN = []
for _n in range(2, 16):
    _m, _u, _chi, _rb, _ = join([(v, (high - low) / 2) for _, _, v, low, high in SUN[:_n]])
    RUN.append((SUN[_n - 1][1], SUN[_n - 1][0], _m, _u * max(1, _rb), _rb))

# Balls against balances
B_MEAN, B_U, B_CHI, B_RB, _ = join([r[2:] for r in SEVEN if r[1] == "ball"])
K_MEAN, K_U, K_CHI, K_RB, _ = join([r[2:] for r in SEVEN if r[1] == "balance"])
GAP = (K_MEAN - B_MEAN) / math.hypot(B_U, K_U)
GAP_WIDE = (K_MEAN - B_MEAN) / math.hypot(B_U * B_RB, K_U * K_RB)

# Fifteen honest bars: the chance that exactly k of them hold
CHANCE = [math.comb(15, k) * 0.683 ** k * 0.317 ** (15 - k) for k in range(16)]

# n balls with own and shared parts of ex:con-shared-balls
OWN2, SHARED2 = 79.1, 113.3
MANY = {n: math.sqrt(OWN2 / n + SHARED2) for n in range(1, 21)}

assert f"{TRUE_V:.2f} {D_MEAN:.2f} {D_S:.2f} {D_U:.2f} {V_BALL:.1f} {V_BALL_U:.2f} {W_MEAN:.1f} {W_U:.1f}" == "14.71 30.80 0.35 0.11 15.3 0.16 14.8 0.3"
assert WIDTHS == [31.0, 30.5, 31.0, 31.0, 30.5, 30.5, 31.0, 31.5, 30.5, 30.5] and WATER == [14.4, 15.4, 14.6]
assert [f"{r[2]:.3f} {r[3]:.3f} {r[4]:.1f}" for r in RUN if r[1] in ("Adams", "Millstone Hill", "Soviets")] == ["92.938 0.021 3.8", "92.878 0.006 5.8", "92.915 0.012 19.2"]
assert f"{B_MEAN:.3f} {B_U:.3f} {K_MEAN:.3f} {K_U:.3f} {GAP:.1f} {GAP_WIDE:.1f}" == "0.621 0.056 0.835 0.045 3.0 1.8"
assert f"{sum(CHANCE[:3]):.1e} {sum(CHANCE[9:13]):.2f} {math.sqrt(15 * 0.683 * 0.317):.1f}" == "1.7e-05 0.73 1.8"
assert [f"{MANY[n]:.1f}" for n in (1, 2, 4, 10)] == ["13.9", "12.4", "11.5", "11.0"] and f"{math.sqrt(SHARED2):.1f}" == "10.6"

__all__ = ["AU", "BALL", "B_MEAN", "B_RB", "B_U", "CHANCE", "CONST", "D_MEAN", "D_S", "D_U", "FIRST", "GAP", "GAP_WIDE", "K_MEAN", "K_RB", "K_U", "MANY", "NA", "RUN", "SHARED2", "TRUE_D",
           "TRUE_V", "V_BALL", "V_BALL_U", "WATER", "WIDTHS", "W_MEAN", "W_U", "count"]
