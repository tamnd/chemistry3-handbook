"""The model curves of Chapter 2 of E3. Every curve here is a model of this book: its shape counts, its numbers are chosen. The text and the captions say so.

SEEDS and WALK. Between the glass transition (−5 °C) and the melting point (60 °C) the order of starch in bread comes back. A seed forms more easily the colder it is.
A chain moves more easily the warmer it is. The rate of the model is the product of both.
"""

import numpy as np

GLASS, MELT = -5.0, 60.0                # °C, starch gel with half its mass water (Slade and Levine, cited in alpers2021)
WALK_A, SEED_B = 5.0, 193.0             # K, chosen so that the top lies at 4 °C


def walk(t):
    """How easily the chains move, from 0 to 1."""
    t = np.asarray(t, float)
    out = np.zeros_like(t)
    warm = t > GLASS + 0.05
    out[warm] = np.exp(-WALK_A / (t[warm] - GLASS))
    return out


def seeds(t):
    """How easily a seed forms, 1 at the glass transition and 0 at the melting point."""
    t = np.asarray(t, float)
    out = np.zeros_like(t)
    cold = t < MELT - 0.05
    out[cold] = np.exp(-SEED_B * (1 / (MELT - t[cold]) - 1 / (MELT - GLASS)))
    return np.minimum(out, 1.0)


GRID = np.linspace(GLASS, MELT, 6501)
TOP = float((walk(GRID) * seeds(GRID)).max())
TOP_AT = float(GRID[int((walk(GRID) * seeds(GRID)).argmax())])


def rate(t):
    """The rate at which the order comes back, 1 at its top."""
    return walk(t) * seeds(t) / TOP


def opened(t, middle=62.0, wide=2.0):
    """The part of the grains that have lost their order at the temperature t."""
    return 1 / (1 + np.exp(-(np.asarray(t, float) - middle) / wide))


def swelling(t, middle=62.0, cold=1.5, hot=14.0):
    """Grams of swollen grain for each gram of dry starch. 14 at 95 °C is the number of a wheat starch in renzetti2025, 1.5 in cold water is chosen."""
    t = np.asarray(t, float)
    return cold + (hot - cold) * opened(t, middle) * np.clip(0.12 + 0.88 * (t - 55) / 40, 0.12, 1.0)


def width(t):
    """The width of a grain against the dry grain, from the swelling: a dry grain has 1.5 g/cm³ and the water it takes up 1.0 g/cm³."""
    dry = 1 / 1.5
    return ((dry + swelling(t) - 1.0) / dry) ** (1 / 3)


if __name__ == "__main__":
    print("top at", TOP_AT, "with", TOP)
    for t in (-18, 0, 4, 8.2, 15, 20, 22, 30, 40):
        print(t, [round(float(f([t])[0]), 3) for f in (seeds, walk, rate)])
    for t in (20, 55, 60, 62, 65, 70, 75, 80, 95):
        print(t, round(float(opened(t)), 3), round(float(swelling(t)), 2), round(float(width(t)), 2))
