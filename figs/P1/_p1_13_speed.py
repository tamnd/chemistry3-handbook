"""Shared by the figures of P1, sections 13.4 and 13.5: the curve of the speeds in a gas (Maxwell), and the numbers of the text."""

import math

from _p1_13_law import R

MASS = {"H2": 2.016, "He": 4.0026, "N2": 28.014, "O2": 31.998, "CO2": 44.009}         # g/mol, five digits as in the text
ROOM = 298.15                                                                         # K


def rms(M, T):
    """The root of the mean square of the speed in m/s; M in g/mol."""
    return math.sqrt(3000 * R * T / M)


def mean(M, T):
    return math.sqrt(8000 * R * T / (math.pi * M))


def top(M, T):
    """The most common speed."""
    return math.sqrt(2000 * R * T / M)


def curve(v, M, T):
    """The share of the molecules for each m/s at the speed v."""
    u = v / top(M, T)
    return 4 / math.sqrt(math.pi) * u * u * math.exp(-u * u) / top(M, T)


def faster(v, M, T):
    """The share of the molecules that are faster than v."""
    u = v / top(M, T)
    return math.erfc(u) + 2 / math.sqrt(math.pi) * u * math.exp(-u * u)


# the speeds of the text at 25 degrees Celsius
assert [round(rms(m, ROOM)) for m in MASS.values()] == [1921, 1363, 515, 482, 411]
assert (round(top(28.014, ROOM)), round(mean(28.014, ROOM))) == (421, 475)
# the curve against its own sums: all the molecules, the mean speed, the mean square, and the tail
_v = [0.5 + i for i in range(6000)]
_w = [curve(v, 28.014, 300) for v in _v]
assert abs(sum(_w) - 1) < 1e-6
assert abs(sum(v * w for v, w in zip(_v, _w, strict=True)) / mean(28.014, 300) - 1) < 1e-5
assert abs(math.sqrt(sum(v * v * w for v, w in zip(_v, _w, strict=True))) / rms(28.014, 300) - 1) < 1e-5
assert abs(sum(w for v, w in zip(_v, _w, strict=True) if v > 1000) / faster(1000, 28.014, 300) - 1) < 1e-4
