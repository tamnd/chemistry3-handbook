"""Shared by the figures of P1, Sections 6.3 and 6.4: the cloud of 1s of hydrogen, with lengths in pm. The text has the same
numbers."""

import math

from _p1_06 import A0

from chb import orbitals

WALL = "#C2410C"                          # the nucleus


def density(r):
    """The square of the wave function of 1s at the distance r, in 1/pm^3."""
    return math.exp(-2 * r / A0) / (math.pi * A0 ** 3)


def shell(r):
    """The room of a shell of 1 pm at the distance r, in pm^3."""
    return 4 * math.pi * r * r


def inside(r):
    """The share of the dots inside a ball of the radius r."""
    x = r / A0
    return 1 - math.exp(-2 * x) * (1 + 2 * x + 2 * x * x)


assert f"{density(0):.2e}" == "2.15e-06" and round(shell(A0), -1) == 35190
assert [round(1e4 * shell(r) * density(r), 1) for r in (5, 20, A0, 100, 200)] == [5.6, 50.7, 102.3, 61.6, 5.6]
assert [round(100 * inside(k * A0), 1) for k in (1, 2, 3, 4)] == [32.3, 76.2, 93.8, 98.6]
assert round(100 * inside(140.8), 1) == 90.0 and round(100 * inside(70.8), 1) == 50.0
assert abs(sum(shell(k + 0.5) * density(k + 0.5) for k in range(53)) - inside(53)) < 1e-4      # a sum over shells of 1 pm


def one_s(count):
    """Places of the electron of 1s in pm: x, y, z."""
    return [(A0 * p[0], A0 * p[1], A0 * p[2]) for p in orbitals.cloud(1, 0, 0, count).tolist()]
