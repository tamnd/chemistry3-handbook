"""Numbers and sums for Chapter 10 of I2: steps of complexes with ammonia and with en.

Sources, all read on page images on 24 December 2026:

* AMMONIA and EN: J. Bjerrum and P. Andersen, Kgl. Danske Vidensk. Selsk., Mat.-fys. Medd. 22, no. 7
  (1945), tables 2 and 1.
* COPPER_STEPS, GLASSES: J. Bjerrum, the same series, 11, no. 5 (1931), tables 4 and 3.
* LIGHT, SINGLE: J. Bjerrum, the same series, 11, no. 10 (1932), tables 24 and 26.

Every ammonia number holds in 2 mol/L of an ammonium salt, which gives it its own ionic strength. Do not mix it
with a number of `_i2_constants.py`, which is for ionic strength 0.
"""
import math

# log K1, log K2 and so on. Ammonia: 2 mol/L of an ammonium salt, 30 °C.
AMMONIA = {
    "Ni": [2.795, 2.24, 1.73, 1.19, 0.75, 0.03],
    "Co": [2.11, 1.63, 1.05, 0.76, 0.18, -0.62],
    "Zn": [2.37, 2.44, 2.50, 2.15],
}
# Copper with ammonia: 2 mol/L of an ammonium salt, 18 °C.
COPPER_K = [20.5e3, 4.67e3, 1.098e3, 0.2012e3, 0.345]
AMMONIA["Cu"] = [math.log10(k) for k in COPPER_K]
# en: 1 mol/L of a potassium salt, 30 °C; zinc 1 mol/L of another potassium salt, 25 °C.
EN = {
    "Mn": [2.73, 2.06, 0.88],
    "Fe": [4.28, 3.25, 1.99],
    "Co": [5.89, 4.83, 3.10],
    "Ni": [7.66, 6.40, 4.55],
    "Zn": [5.92, 5.15, 1.86],
}
# Thirteen glasses of copper with ammonia: total copper, total ammonia, free ammonia, held for each copper.
GLASSES = [
    (0.02136, 0.01147, 0.0000362, 0.5351), (0.01068, 0.008608, 0.0000655, 0.7998),
    (0.02135, 0.01725, 0.0000660, 0.8046), (0.01069, 0.01145, 0.0001049, 1.062),
    (0.01069, 0.01713, 0.0002380, 1.580), (0.01069, 0.02289, 0.000533, 2.092),
    (0.02136, 0.04598, 0.000559, 2.126), (0.02136, 0.05754, 0.001208, 2.637),
    (0.02136, 0.06790, 0.002635, 3.055), (0.02136, 0.06911, 0.002848, 3.102),
    (0.02136, 0.08030, 0.00641, 3.459), (0.02145, 0.08245, 0.00714, 3.511),
    (0.05365, 0.2735, 0.06275, 3.926),
]
HALF_WAY = [3.281e-5, 2.094e-4, 9.795e-4, 6.982e-3]
WAVES = [700, 676, 650, 630, 610, 590, 578, 546, 520]
# Copper with 0 to 5 ammonia, in L/(mol cm). None where nothing was measured.
SINGLE = {
    0: [None, 5.00, 3.31, 2.18, 1.27, 0.76, 0.54, 0.20, None],
    1: [18.0, 14.6, 10.9, 8.0, 5.0, 3.3, 1.9, 0.0, None],
    2: [28.4, 29.2, 26.9, 23.0, 18.7, 13.1, 10.8, 6.8, 4.0],
    3: [36.4, 37.7, 39.6, 40.9, 37.7, 33.1, 27.8, 13.8, 6.5],
    4: [28.0, 33.6, 40.8, 45.2, 51.1, 53.6, 53.1, 43.9, 29.4],
    5: [None, None, 82.6, 83.3, 76.6, 63.2, 53.5, 27.5, None],
}
# Seven of his twelve mixtures: free ammonia and what the light meter showed.
LIGHT = {
    "XII": (0.0, [None, 5.00, 3.31, 2.18, 1.27, 0.76, 0.54, 0.20, None]),
    "XI": (0.0000356, [None, 10.46, 7.98, 5.95, 4.05, 2.65, 1.91, 0.68, None]),
    "X": (0.0001021, [None, 16.46, 13.68, 11.14, 8.37, 5.92, 4.48, 1.97, None]),
    "IX": (0.0002415, [None, 22.68, 20.46, 17.70, 14.35, 10.94, 8.70, 4.66, None]),
    "VII": (0.000908, [30.8, 31.6, 31.6, 30.8, 27.8, 23.6, 20.2, 11.8, 6.39]),
    "V": (0.00513, [31.9, 34.9, 39.2, 41.8, 42.45, 41.4, 38.4, 27.25, 16.95]),
    "III": (0.1057, [None, 35.35, 41.95, 46.9, 51.1, 53.0, 52.15, 42.45, 27.7]),
}


def betas(logs):
    """1, beta1, beta2 and so on from the logarithms of the steps."""
    out = [1.0]
    for x in logs:
        out.append(out[-1] * 10 ** x)
    return out


def shares(logs, free):
    terms = [b * free ** n for n, b in enumerate(betas(logs))]
    return [t / sum(terms) for t in terms]


def mean(logs, free):
    return sum(n * s for n, s in enumerate(shares(logs, free)))


def free_from_totals(logs, metal, ligand):
    """The one free concentration that fits both totals, by halving."""
    low, high = 0.0, ligand
    for _ in range(200):
        mid = (low + high) / 2
        if mid + metal * mean(logs, mid) > ligand:
            high = mid
        else:
            low = mid
    return (low + high) / 2


def free_at_mean(logs, wanted):
    low, high = -9.0, 3.0
    for _ in range(200):
        mid = (low + high) / 2
        if mean(logs, 10 ** mid) > wanted:
            high = mid
        else:
            low = mid
    return 10 ** ((low + high) / 2)


def drops(logs):
    return [a - b for a, b in zip(logs, logs[1:])]


def counted(seats):
    """Drop of log K from one step to the next, if all seats are alike: log of K_n / K_(n+1)."""
    k = [(seats - n + 1) / n for n in range(1, seats + 1)]
    return [math.log10(a / b) for a, b in zip(k, k[1:])]


def check():
    for c_m, c_l, free, held in GLASSES:
        assert abs((c_l - free) / c_m - held) < 0.012, (c_m, held)
        assert abs(mean(AMMONIA["Cu"], free) - held) < 0.06, (free, held)
    assert abs(sum(AMMONIA["Ni"]) - 8.735) < 1e-9
    for numeral, (free, seen) in LIGHT.items():
        part = shares(AMMONIA["Cu"], free)
        for i, value in enumerate(seen):
            single = [SINGLE[n][i] or 0 for n in range(6)]
            if value and all(SINGLE[n][i] is not None for n in range(6) if part[n] > 0.02):
                assert abs(sum(p * e for p, e in zip(part, single)) - value) < 0.05 * value + 0.35, (numeral, i)


check()
