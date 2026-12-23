"""Two neighbours of pentane and two neighbours of 2,2-dimethylpropane for S14, Chapter 9: the closest pairs that a search found. Places
in angstroms, x to the right, y up, z toward the reader.

The shape of each molecule is that of its record in structures/. The search took 200 random starts for each kind and moved the second
molecule downhill in energy, with one curve of 12 and 6 for each two atoms whose lowest point is at the sum of the radii (H 1.40, C 1.96). It
is a picture of a good contact, and not the place of the molecules in a crystal. interactive/turn-the-pentanes has the same numbers.
"""

import math

PAIRS = {
    "chain": {
        "symbols": "CCCCCHHHHHHHHHHHH",
        "bonds": [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (0, 6), (0, 7), (1, 8), (1, 9), (2, 10), (2, 11), (3, 12), (3, 13), (4, 14), (4, 15), (4, 16)],
        "one": [(-2.52, -1.98, 0.3), (-1.26, -1.9, -0.55), (-0, -2, 0.31), (1.26, -1.92, -0.55), (2.52, -2.02, 0.3),
              (-2.57, -2.93, 0.84), (-3.41, -1.91, -0.33), (-2.55, -1.17, 1.03), (-1.26, -0.95, -1.1), (-1.27, -2.71, -1.29),
              (-0.01, -2.95, 0.86), (0.01, -1.19, 1.05), (1.26, -2.73, -1.29), (1.28, -0.97, -1.1), (3.41, -1.96, -0.33),
              (2.55, -2.97, 0.84), (2.57, -1.21, 1.03)],
        "two": [(-2.51, 2.01, -0.34), (-1.27, 1.93, 0.53), (0, 2, -0.31), (1.25, 1.91, 0.57), (2.52, 1.98, -0.26),
              (-2.54, 2.95, -0.9), (-3.41, 1.96, 0.28), (-2.55, 1.19, -1.06), (-1.29, 0.99, 1.1), (-1.28, 2.75, 1.26),
              (0.02, 2.93, -0.88), (0.01, 1.18, -1.04), (1.25, 2.73, 1.3), (1.24, 0.97, 1.14), (3.4, 1.91, 0.39),
              (2.58, 2.92, -0.82), (2.57, 1.15, -0.98)],
    },
    "cross": {
        "symbols": "CCCCCHHHHHHHHHHHH",
        "bonds": [(0, 1), (1, 2), (1, 3), (1, 4), (0, 5), (0, 6), (0, 7), (2, 8), (2, 9), (2, 10), (3, 11), (3, 12), (3, 13), (4, 14), (4, 15), (4, 16)],
        "one": [(-1.31, -1.82, 0.2), (0, -2.61, 0), (-0.32, -4.02, -0.49), (0.88, -1.89, -1.04), (0.75, -2.69, 1.34),
              (-1.11, -0.8, 0.55), (-1.95, -2.31, 0.93), (-1.87, -1.75, -0.74), (0.59, -4.61, -0.64), (-0.95, -4.56, 0.23),
              (-0.86, -4, -1.45), (1.82, -2.43, -1.2), (0.36, -1.82, -2), (1.12, -0.87, -0.71), (1.69, -3.24, 1.23),
              (1, -1.69, 1.71), (0.15, -3.2, 2.1)],
        "two": [(-1.33, 2.7, 0.76), (0, 2.61, -0), (0.55, 4.02, -0.26), (1.01, 1.81, 0.84), (-0.22, 1.89, -1.34),
              (-1.75, 1.71, 0.95), (-2.08, 3.27, 0.18), (-1.2, 3.21, 1.72), (1.5, 3.98, -0.8), (-0.15, 4.61, -0.86),
              (0.72, 4.55, 0.68), (1.97, 1.72, 0.33), (1.19, 2.3, 1.81), (0.65, 0.8, 1.04), (0.71, 1.81, -1.91),
              (-0.62, 0.88, -1.19), (-0.94, 2.44, -1.96)],
    },
}
CLOSE = 3.4                                        # angstroms: two hydrogen atoms that nearly touch


def near(pair):
    """The pairs (atom of the first molecule, atom of the second) of hydrogen atoms that nearly touch."""
    one = [(i, p) for i, (s, p) in enumerate(zip(pair["symbols"], pair["one"], strict=True)) if s == "H"]
    two = [(j, q) for j, (s, q) in enumerate(zip(pair["symbols"], pair["two"], strict=True)) if s == "H"]
    return [(i, j) for i, p in one for j, q in two if math.dist(p, q) < CLOSE]


assert (len(near(PAIRS["chain"])), len(near(PAIRS["cross"]))) == (17, 10)
