"""The numbers of Q2 Chapter 6: the entropy and the heat of a gas from masses, constants of turning and wavenumbers.

Temperatures are in K, masses in u, constants of turning and waves in 1/cm, entropies in J/(mol K), energies in kJ/mol. The Go
package examples/Q2/states does the same sums on its own, so the two test each other.
"""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K_B, H, N_A, U, LIGHT = 1.380649e-23, 6.62607015e-34, 6.02214076e23, 1.66053906892e-27, 2.99792458e10
R, ROOM, BAR = K_B * N_A, 298.15, 1e5
HC_K = H * LIGHT / K_B                  # 1.4388 K for one 1/cm
WAVE = H * LIGHT * N_A / 1000           # kJ/mol of one 1/cm
RUNS = os.path.join(HERE, "..", "..", "data", "Q2")
KJ = 2625.4996                          # kJ/mol of one hartree
MASS = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Ne": 20.180, "Ar": 39.95, "He": 4.0026}


def flight(mass, t=ROOM, p=BAR):
    """The entropy of a gas of things with this mass."""
    q = (2 * math.pi * mass * U * K_B * t / H**2) ** 1.5 * K_B * t / p
    return R * (math.log(q) + 2.5)


def turn(constants, sigma, t=ROOM):
    """The entropy of turning, from one constant for a line of atoms or from three for any other molecule."""
    if len(constants) == 1:
        return R * (math.log(t / (sigma * HC_K * constants[0])) + 1)
    a, b, c = (HC_K * x for x in constants)
    return R * (math.log(math.sqrt(math.pi) / sigma * math.sqrt(t**3 / (a * b * c))) + 1.5)


def shake(wave, t=ROOM):
    """The entropy of one spring."""
    x = HC_K * wave / t
    return R * (x / math.expm1(x) - math.log(-math.expm1(-x)))


def free(wave, t=ROOM, large=1e-44):
    """The entropy of a free turn whose moment belongs to the wave. The moment is held under `large`, in kg m2, as Grimme 2012 does it."""
    i = H / (8 * math.pi**2 * wave * LIGHT)
    i = i * large / (i + large)
    return R * (0.5 + math.log(math.sqrt(8 * math.pi**3 * i * K_B * t / H**2)))


def weight(wave, at=100.0):
    return 1 / (1 + (at / wave) ** 4)


def mixed(wave, t=ROOM, at=100.0):
    w = weight(wave, at)
    return w * shake(wave, t) + (1 - w) * free(wave, t)


def raised(wave, t=ROOM, at=100.0):
    return shake(max(wave, at), t)


def zero(wave):
    """The energy of a spring at 0 K."""
    return WAVE * wave / 2


def warm(wave, t=ROOM):
    """What a spring takes up between 0 K and t."""
    return WAVE * wave / math.expm1(HC_K * wave / t)


def in_a_well(wave_high, b, fold=3, size=60, levels=False, t=ROOM):
    """The entropy of a turn with `fold` equal valleys of the height wave_high, both in 1/cm, b is its constant. The levels come from
    a table of free turns. One turn by a valley brings the same picture back, so only one level in `fold` counts: the sum is divided."""
    m = np.arange(-size, size + 1)
    table = np.diag(b * m**2.0 + wave_high / 2)
    for i in range(len(m) - fold):
        table[i, i + fold] = table[i + fold, i] = -wave_high / 4
    e = np.linalg.eigvalsh(table)
    if levels:
        return e
    x = HC_K * (e - e[0]) / t
    w = np.exp(-x)
    return float(R * ((x * w).sum() / w.sum() + math.log(w.sum() / fold)))


def table(folder, name):
    with open(os.path.join(RUNS, folder, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
