"""Shared by the figures of P1, Chapter 12: the sum and the difference of two 1s waves, the magnet, and the level diagram.

The waves are those of the hydrogen atom, exp(-r) with r in Bohr radii. The energies of the ion H2+ come from the sum and the
difference of two such waves and from nothing else, which is the simplest calculation that there is. Its known results are
checked here: the floor at 2.49 Bohr radii with a depth of 1.76 eV.
"""

import math

import numpy as np

from chb.figlib import boxes, tint

BOHR = 52.917721                     # pm
HARTREE = 27.211386                  # eV
MARK = "#0F6868"                     # a line or a word that is not a thing
DOWN, UP = "#0F6868", "#B3471B"      # the lower (bonding) and the upper (antibonding) level
IRON, OXYGEN, NITROGEN = "#5B6470", "#9CCBEA", "#D5DADF"


def overlap(d):
    """The overlap of two 1s waves whose nuclei are d pm apart."""
    r = d / BOHR
    return math.exp(-r) * (1 + r + r * r / 3)


def ion(d, sign=1):
    """The energy of H2+ in eV against H and H+ far apart: +1 for the sum of the two waves, -1 for the difference."""
    r = d / BOHR
    j = 1 / r - math.exp(-2 * r) * (1 + 1 / r)
    k = math.exp(-r) * (1 + r)
    return (1 / r - (j + sign * k) / (1 + sign * overlap(d))) * HARTREE


_floor = min(range(60, 400), key=ion)
assert _floor == 132 and round(ion(_floor), 2) == -1.76
D = 105.8                            # pm, two Bohr radii, close to the measured 105.2 pm of H2+
MIDDLE = 4 / (2 * (1 + overlap(D)))  # the density in the middle against that of two half clouds
assert round(overlap(D), 2) == 0.59 and round(MIDDLE, 2) == 1.26 and round(ion(D), 2) == -1.46
assert round(ion(D, -1), 1) == 9.2

# The rule for the magnet: mu0 NA muB^2 n (n + 2) / (3 k T) in 1e-9 m^3/mol, at 293.15 K, with SI constants.
MU_B, MU_0, N_A, K_B = 9.2740101e-24, 1.25663706e-6, 6.02214076e23, 1.380649e-23


def pull(n, kelvin=293.15):
    """The molar susceptibility of a gas with n single electrons in each molecule, in 1e-9 m^3/mol."""
    return MU_0 * N_A * MU_B ** 2 * n * (n + 2) / (3 * K_B * kelvin) * 1e9


assert [round(pull(n), 1) for n in (1, 2, 3)] == [16.1, 42.9, 80.4]


def wave(x, at):
    """The 1s wave of a nucleus at `at` on the line through the nuclei, both in pm, with the height 1 at the nucleus."""
    return np.exp(-np.abs(np.asarray(x, float) - at) / BOHR)


def dots(d, sign, count, seed=12):
    """Places of the electron for the sum (+1) or the difference (-1), drawn by chance from the square: x along the line
    and y across it, in pm, and the sign of the wave there."""
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < count:
        # a point from one of the two clouds, kept with a chance that turns the two clouds into the square of the sum
        r = rng.gamma(3, BOHR / 2)
        v = rng.normal(size=3)
        x, y, z = r * v / np.linalg.norm(v) + np.array([rng.choice([-d / 2, d / 2]), 0, 0])
        a = math.exp(-math.dist((x, y, z), (-d / 2, 0, 0)) / BOHR)
        b = math.exp(-math.dist((x, y, z), (d / 2, 0, 0)) / BOHR)
        if rng.random() < (a + sign * b) ** 2 / (2 * (a * a + b * b)):
            out.append((x, y, a + sign * b))
    return out


def poles(c, x, y, gap=1.0, height=1.5, length=1.5, names=True):
    """The two poles of a strong magnet with the middle of the gap at (x, y): blocks that get narrower to the gap."""
    for s, name in ((-1, "N"), (1, "S")):
        a, b = x + s * gap / 2, x + s * (gap / 2 + length)
        k = x + s * (gap / 2 + 0.45)
        c.polygon([(a, y - 0.28 * height), (k, y - height / 2), (b, y - height / 2), (b, y + height / 2),
                   (k, y + height / 2), (a, y + 0.28 * height)], fill=tint(IRON, 0.45), color="ink", width=0.8)
        if names:
            c.text((x + s * (gap / 2 + 0.6 * length + 0.1), y), name)


def level(c, x, y, half=0.42, color="ink", arrows="", size=0.5):
    """A level as a line, with the electrons on it."""
    c.segment((x - half, y), (x + half, y), color=color, width=1.6)
    if arrows:
        boxes.spin(c, x, y, arrows, size)


def pair_of_levels(c, x, y, down, up, left="", right="", low="", high="", wide=1.35, half=0.42, names=True, size=0.5):
    """The levels of two equal atoms at the height y, and between them the lower and the higher level of the molecule.
    left, right, low and high are the electrons on each level."""
    for s, e in ((-1, left), (1, right)):
        for q in (y - down, y + up):
            c.segment((x + s * (wide - half), y), (x + s * half, q), color="muted", width=0.6, dash="dashed")
        level(c, x + s * wide, y, half, arrows=e, size=size)
    level(c, x, y - down, half, DOWN, low, size)
    level(c, x, y + up, half, UP, high, size)
    if names:
        c.label((x + half, y + up), r"\sigma^*", pos="right", gap=3, color=UP)
        c.label((x + half, y - down), r"\sigma", pos="right", gap=3, color=DOWN)
