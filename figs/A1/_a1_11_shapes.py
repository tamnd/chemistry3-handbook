"""The patterns that can be left over after a line, for the figures of A1, Chapter 11. Simulated with fixed seeds."""

import numpy as np

X10 = np.arange(1, 11.0)


def clean(x, d, size):
    """Take the line and the mean out of d, and give it the scatter size."""
    x, d = np.asarray(x, float), np.asarray(d, float)
    k = np.polyfit(x, d, 1)
    d = d - np.polyval(k, x)
    return d * size / np.sqrt((d ** 2).sum() / (len(x) - 2))


def cloud(seed, n=10):
    return np.random.default_rng(seed).normal(0, 1, n)


def arch(x, seed=1, noise=0.12):
    m = np.mean(x)
    return 1 - ((x - m) / (x.max() - m)) ** 2 * 1.9 + noise * cloud(seed, len(x))


def funnel(x, seed=5):
    """Leftovers that grow with the amount. The signs change and the size is the amount times a number near one."""
    rng = np.random.default_rng(seed)
    sign = np.where(rng.permutation(np.arange(len(x)) % 2) == 0, 1, -1)
    return sign * x / x.max() * rng.uniform(0.7, 1.15, len(x))


ORDER = (6, 2, 9, 4, 10, 1, 7, 3, 8, 5)                      # the glass that is read first, second, ...


def drift(noise=0.18, seed=3):
    """Leftovers that climb with the order of the reading, listed by the amount 1 to 10."""
    out = np.zeros(10)
    for k, v in enumerate(ORDER):
        out[v - 1] = (k - 4.5) / 4.5
    return out + noise * cloud(seed)


__all__ = ["ORDER", "X10", "arch", "clean", "cloud", "drift", "funnel"]
