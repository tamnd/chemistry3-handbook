"""Shared by the figures of the home lab of P1, Chapter 6: 100 simulated drops of a pen. Each drop misses the centre by chance
to the side and up or down, with a spread of 2.5 cm in each direction. interactive/darts-turn/figure.js draws the same dots
with the same rule for the random numbers."""

import math

SPREAD, SEED = 2.5, 21
DOT, RING = "#1D4ED8", "#9AA3B2"


def drops(count=100, seed=SEED):
    """(distance in cm, angle) of each dot; the random numbers are those of Lehmer, x -> 16807 x mod (2^31 - 1)."""
    x, u = seed, []
    for _ in range(20 + 2 * count):
        x = x * 16807 % 2147483647
        u.append(x / 2147483647)
    u = u[20:]
    return [(SPREAD * math.sqrt(-2 * math.log(a)), 2 * math.pi * b) for a, b in zip(u[::2], u[1::2])]


def count(dots, wide=1.0, rings=10):
    """Dots in each ring, and dots for each cm^2."""
    n = [sum(k * wide <= r < (k + 1) * wide for r, _ in dots) for k in range(rings)]
    return n, [m / (math.pi * wide * wide * (2 * k + 1)) for k, m in enumerate(n)]


DOTS = drops()
COUNTS, DENSE = count(DOTS)
assert COUNTS == [10, 21, 23, 18, 16, 9, 2, 1, 0, 0] and [round(d, 2) for d in DENSE[:8]] == [3.18, 2.23, 1.46, 0.82, 0.57, 0.26, 0.05, 0.02]
exact = [100 * (math.exp(-k * k / 12.5) - math.exp(-(k + 1) ** 2 / 12.5)) for k in range(10)]
assert all(abs(n - e) < 6 for n, e in zip(COUNTS, exact))          # the run is a usual one
