"""The two sets of ten points of the opening of A1, Chapter 11. Both have the same best line, scatter and r squared."""

from _a1_11 import best

X = tuple(range(1, 11))
CURVED = tuple(0.08 * x * (1 - 0.0282 * x) for x in X)
STRAIGHT = (0.1150, 0.1629, 0.1953, 0.2830, 0.3031, 0.3687, 0.4545, 0.5125, 0.5565, 0.5799)


def fit(y):
    return best(X, y)


for _y in (CURVED, STRAIGHT):
    _a, _b, _s, _r, _ = fit(_y)
    assert (round(_a, 3), round(_b, 3), round(_s, 3), round(_r, 2)) == (0.050, 0.055, 0.018, 0.99)

__all__ = ["CURVED", "STRAIGHT", "X", "fit"]
