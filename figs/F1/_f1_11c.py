"""Shared by the figures of F1, Chapter 11, Section 11.3: a row of throws, and the molecules in a small box of air."""

import math

AIR = 1e5 / (1.380649e-23 * 298.15)     # molecules in 1 m3 at 1 bar and 25 degrees Celsius
assert f"{AIR:.3g}" == "2.43e+25"
BOX = AIR * 1e-24                       # in a cube with an edge of 10 nm
assert round(BOX) == 24 and round(100 / math.sqrt(BOX)) == 20 and round(16 * BOX) == 389 and round(100 / math.sqrt(16 * BOX)) == 5


def surplus(run, throws):
    """Heads minus half of the throws after 0, 1, 2, ... throws. The rule of Park and Miller, as in interactive/share-of-heads."""
    x, out = 7919 * run + 13, [0.0]
    for _ in range(20):
        x = x * 16807 % 2147483647
    for _ in range(throws):
        x = x * 16807 % 2147483647
        out.append(out[-1] + (0.5 if 2 * x < 2147483647 else -0.5))
    return out
