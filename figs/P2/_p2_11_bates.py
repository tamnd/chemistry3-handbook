"""The analysis of the readings of Bates and Bower (1954) for the figures of the data lab in P2, Chapter 11.

Each figure opens the table by its full name and gives the columns to these functions. Each number of the text is checked.
"""

import numpy as np

STEP = 0.05916                                    # V for a factor of ten at 25 C, as in the text
E0 = 0.22234                                      # V, the value of the authors


def without_log(m, e, step=STEP):
    """E with the two logarithms taken away: the standard voltage, if the ions did not feel each other."""
    return e + 2 * step * np.log10(m)


def squeezed(m):
    """The root of m, bent as the theory of the ion clouds asks."""
    return np.sqrt(m) / (1 + np.sqrt(m))


def line(x, y):
    """Least squares: the value at 0, the slope, and the standard error of the value at 0."""
    b, a = np.polyfit(x, y, 1)
    s = np.sqrt(np.sum((y - a - b * x) ** 2) / (len(x) - 2))
    return a, b, s * np.sqrt(1 / len(x) + x.mean() ** 2 / np.sum((x - x.mean()) ** 2))


def checked(m, e):
    """The third column of the table of the lab, after a check of each number that the text gives."""
    y = without_log(m, e)
    assert [f"{v:.5f}" for v in y] == ["0.22413", "0.22484", "0.22614", "0.22748", "0.22917", "0.23185", "0.23292", "0.23401"]
    a, b, _ = line(np.log10(m), e)
    assert round(a, 3) == 0.238 and round(1e3 * b) == -113
    roots = [line(np.sqrt(m[:n]), y[:n]) for n in (8, 4, 3)]
    assert [f"{r[0]:.4f}" for r in roots] == ["0.2236", "0.2226", "0.2225"]
    bent = [line(squeezed(m[:n]), y[:n]) for n in (4, 3)]
    assert [f"{r[0]:.5f}" for r in bent] == ["0.22245", "0.22240"]
    assert all(r[2] < 1e-4 for r in roots[1:] + bent)
    return y
