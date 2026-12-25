"""The line of the ratio of nitrogen to phosphorus in mixtures of DNA and protein, used by two figures of B3 Chapter 1."""

from _b3 import DNA
from _b3_01 import plot

N, P = 14.007, 30.974
AT, GC = (313.21 + 304.19) / 2, (329.21 + 289.18) / 2       # g/mol of a letter in a strand


def ratio(protein, gc=0.40):
    """Grams of nitrogen for each gram of phosphorus; protein is its share of the mass, with 16 percent of nitrogen."""
    mass = AT * (1 - gc) + GC * gc
    return ((1 - protein) * (3.5 + 0.5 * gc) * N / mass + 0.16 * protein) / ((1 - protein) * P / mass)


def frame(c, height):
    at = plot(c, 1.5, 1.25, 11.5, height, (0, 20), (1.6, 2.1), [0, 5, 10, 15, 20], [1.6, 1.7, 1.8, 1.9, 2.0, 2.1], "percent of protein by mass", "grams of nitrogen for 1 gram of phosphorus", ywords=["1.6", "1.7", "1.8", "1.9", "2.0", "2.1"])
    c.path([at(k / 2, ratio(k / 200)) for k in range(41)], color=DNA, width=2.0)
    return at


__all__ = ["frame", "ratio"]
