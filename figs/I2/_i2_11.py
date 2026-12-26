"""I2, Chapter 11: the numbers and small drawing helpers of the chapter.

All constants come from data/I2/chelate-constants/extract/constants.csv, which is made from three free files of the
program PHREEQC. They belong to an ionic strength of 0 and 25 degrees, and to 1 mol/L.
The model of the arm knows only lengths, angles and staggered turns. It is a model and no measurement.
The game of the lab is computed exactly, from the chances of one throw.
"""

import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "I2" / "chelate-constants" / "extract" / "constants.csv"
RT = 8.314462618 * 298.15 / 1000.0
POWER = RT * math.log(10)  # kJ/mol for one power of ten
WATER = 55.5

HEAT_HUE, FREE_HUE = "#C2410C", "#0E7490"
AMM, ENN, METAL, STRUT = "#1D4ED8", "#0F6868", "#CBD5E1", "#64748B"
GOOD, BAD = "#15803D", "#BE123C"


def table():
    rows = {}
    for r in csv.DictReader(open(DATA, encoding="utf-8")):
        heat = float(r["heat_kj_per_mol"]) if r["heat_kj_per_mol"] else None
        rows[(r["metal"].rstrip("+23") or r["metal"], r["metal"], r["ligand"], int(r["number"]), r["file"].split(".")[0])] = (float(r["log_beta"]), heat)
    return rows


ROWS = {(k[1], k[2], k[3], k[4]): v for k, v in table().items()}


def beta(metal, ligand, number, file="minteq"):
    return ROWS[(metal, ligand, number, file)][0]


def heat(metal, ligand, number, file="minteq"):
    return ROWS[(metal, ligand, number, file)][1]


def split(before, after):
    """(log beta, heat) of the first and the second complex: powers of ten, whole gain, heat, freedom, in kJ/mol."""
    powers = after[0] - before[0]
    whole = -POWER * powers
    h = after[1] - before[1]
    return powers, whole, h, whole - h


NICKEL = split(ROWS[("Ni2+", "NH3", 6, "llnl")], ROWS[("Ni2+", "en", 3, "minteq")])
ZINC = split(ROWS[("Zn2+", "NH3", 4, "llnl")], ROWS[("Zn2+", "en", 2, "minteq")])
CADMIUM = split(ROWS[("Cd2+", "NH3", 4, "llnl")], ROWS[("Cd2+", "en", 2, "minteq")])
CADMIUM_METHYL = split(ROWS[("Cd2+", "CH3NH2", 4, "minteq")], ROWS[("Cd2+", "en", 2, "minteq")])
# Copper with four ammonia: from the heats and free energies of formation in the NBS tables of 1982 (Wagman).
COPPER = split((70.6 / POWER, -92.1), ROWS[("Cu2+", "en", 2, "minteq")])


def arm(n, tries=60000, blur=12.0, seed=1, half=30.0, cone=12.0):
    """A chain N-(CH2)n-N, first N on the metal. Returns (mol/L at the place of the second hand, mean N...N in pm, distances)."""
    import numpy as np
    rng = np.random.default_rng(seed + 100 * n)
    lengths = [213.0, 147.0] + [153.0] * (n - 1) + [147.0]
    th = math.radians(109.5)
    turns = np.radians(rng.choice([60.0, 180.0, 300.0], (tries, n)) + rng.normal(0, blur, (tries, n)))
    p = [np.zeros((tries, 3)), np.tile([lengths[0], 0.0, 0.0], (tries, 1))]
    p.append(np.tile([lengths[0] - lengths[1] * math.cos(th), lengths[1] * math.sin(th), 0.0], (tries, 1)))
    for k in range(n):
        a, b, c = p[-3], p[-2], p[-1]
        bc = c - b
        bc /= np.linalg.norm(bc, axis=1)[:, None]
        nn = np.cross(b - a, bc)
        nn /= np.linalg.norm(nn, axis=1)[:, None]
        m = np.cross(nn, bc)
        long, t = lengths[k + 2], turns[:, k][:, None]
        p.append(c - long * math.cos(th) * bc + long * math.sin(th) * (np.cos(t) * m + np.sin(t) * nn))
    ok = np.ones(tries, bool)
    last = len(p) - 1
    for i in range(len(p)):
        for j in range(i + 3, len(p)):
            if not (i == 0 and j == last):
                ok &= np.linalg.norm(p[i] - p[j], axis=1) >= 240
    end = p[-1][ok]
    d = np.linalg.norm(end, axis=1)
    angle = np.degrees(np.arccos(np.clip(end[:, 0] / d, -1, 1)))
    lo, hi = 213.0 - half, 213.0 + half
    a0, a1 = 90.0 - cone, 90.0 + cone
    share = float(np.mean((d > lo) & (d < hi) & (angle > a0) & (angle < a1)))
    litres = 2 * math.pi / 3 * (hi**3 - lo**3) * (math.cos(math.radians(a0)) - math.cos(math.radians(a1))) * 1e-33
    return share / (litres * 6.02214076e23), float(np.mean(np.linalg.norm(end - p[1][ok], axis=1))), d


def ball(pm):
    """One molecule in a ball of this radius, in mol/L."""
    return 1 / (4 / 3 * math.pi * pm**3 * 1e-33 * 6.02214076e23)


def moves(side):
    """The chances of one throw on a sheet of side x side: 1 up, 2 right, 3 down, 4 left, 5 and 6 stay; at the edge the hand stays."""
    out = {}
    for x in range(side):
        for y in range(side):
            to = {}
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0), (0, 0), (0, 0)):
                u, v = x + dx, y + dy
                if not (0 <= u < side and 0 <= v < side):
                    u, v = x, y
                to[(u, v)] = to.get((u, v), 0) + 1 / 6
            out[(x, y)] = to
    return out


def game(side, throws=60):
    """The chance of each number of visits to the middle in `throws` throws, when the hand starts on the field right of the middle."""
    mid = side // 2
    step = moves(side)
    now = {((mid + 1, mid), 0): 1.0}
    for _ in range(throws):
        new = {}
        for (place, n), w in now.items():
            for to, q in step[place].items():
                key = (to, n + (to == (mid, mid)))
                new[key] = new.get(key, 0) + w * q
        now = new
    out = [0.0] * (throws + 1)
    for (_, n), w in now.items():
        out[n] += w
    return out


def mean(chances):
    return sum(n * w for n, w in enumerate(chances))


def check():
    assert abs(POWER - 5.708) < 0.001
    assert abs(beta("Ni2+", "en", 3) - 17.6) < 1e-9 and abs(beta("Ni2+", "NH3", 6, "llnl") - 8.734) < 1e-9
    assert abs(NICKEL[0] - 8.866) < 1e-6 and abs(NICKEL[1] + 50.6) < 0.05
    assert abs(NICKEL[2] + 29.2) < 0.1 and abs(NICKEL[3] + 21.4) < 0.1
    assert abs(CADMIUM_METHYL[1] + 19.1) < 0.05 and 2.8 < CADMIUM_METHYL[2] < 3.1
    assert abs(sum(game(5)) - 1) < 1e-9


check()
